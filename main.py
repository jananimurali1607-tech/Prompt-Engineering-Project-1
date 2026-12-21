import json
import os

from extraction import extract_zero_shot, extract_few_shot
from validation import validate_extraction

print("=" * 50)
print("DECODE LABS")
print("PROMPT ENGINEERING PROJECT 1")
print("ZERO-SHOT AND FEW-SHOT EXTRACTION")
print("=" * 50)


with open("dataset/sample_emails.json", "r", encoding="utf-8") as file:
    emails = json.load(file)

all_results = []

for email in emails:

    email_id = email["email_id"]
    email_text = email["email_text"]

    print(f"\nProcessing Email: {email_id}")

    print("\nRunning Zero-Shot Extraction...")

    try:
        zero_result = extract_zero_shot(email_text)
        zero_validated = validate_extraction(zero_result)
        print("Zero-Shot extraction completed.")

    except Exception as e:
        print("Zero-Shot extraction failed:", e)
        zero_validated = None

    print("\nRunning Few-Shot Extraction...")

    try:
        few_result = extract_few_shot(email_text)
        few_validated = validate_extraction(few_result)
        print("Few-Shot extraction completed.")

    except Exception as e:
        print("Few-Shot extraction failed:", e)
        few_validated = None

    all_results.append({
        "email_id": email_id,
        "zero_shot": zero_validated,
        "few_shot": few_validated
    })

os.makedirs("results", exist_ok=True)

with open(
    "results/extraction_results.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(all_results, file, indent=4, ensure_ascii=False)

print("\n" + "=" * 50)
print("EXTRACTION PROCESS COMPLETED")
print("=" * 50)
print(f"Total Emails Processed: {len(emails)}")
print("Results saved to: results/extraction_results.json")

fields = [
    "customer_name",
    "order_number",
    "complaint_type",
    "severity_level",
    "contact_phone"
]

total_fields = 0
matching_fields = 0
comparison_report = []

for result in all_results:

    zero = result["zero_shot"]
    few = result["few_shot"]

    if zero is None or few is None:
        continue

    email_comparison = {
        "email_id": result["email_id"],
        "field_comparison": {}
    }

    for field in fields:

        zero_value = zero[field]
        few_value = few[field]

        if isinstance(zero_value, str) and isinstance(few_value, str):
            match = zero_value.strip().lower() == few_value.strip().lower()
        else:
            match = zero_value == few_value

        total_fields += 1

        if match:
            matching_fields += 1

        email_comparison["field_comparison"][field] = {
            "zero_shot": zero_value,
            "few_shot": few_value,
            "exact_match": match
        }

    comparison_report.append(email_comparison)


agreement = (
    matching_fields / total_fields * 100
    if total_fields > 0 else 0
)

report = {
    "total_fields_compared": total_fields,
    "matching_fields": matching_fields,
    "non_matching_fields": total_fields - matching_fields,
    "exact_agreement_percentage": round(agreement, 2),
    "email_comparisons": comparison_report
}

with open(
    "results/comparison_report.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(report, file, indent=4, ensure_ascii=False)


print("\nZERO-SHOT VS FEW-SHOT COMPARISON")
print(f"Total fields compared: {total_fields}")
print(f"Matching fields: {matching_fields}")
print(f"Non-matching fields: {total_fields - matching_fields}")
print(f"Exact agreement: {agreement:.2f}%")
print("Comparison report saved successfully!")

print("\n" + "=" * 50)
print("PROJECT EXECUTION FINISHED")
print("=" * 50)
