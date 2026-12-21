# DecodeLabs – Prompt Engineering Project 1

## 1. Project Overview

This project focuses on extracting structured information from unstructured customer complaint emails using Generative AI and Prompt Engineering.

The project implements and compares two prompting techniques:

- Zero-Shot Prompting
- Few-Shot Prompting

Google Gemini is used to process customer emails and generate structured JSON responses. Pydantic is used to validate the extracted information.

## 2. Project Objectives

- Extract structured information from customer complaint emails.
- Implement AI-based Zero-Shot extraction.
- Implement AI-based Few-Shot extraction.
- Convert model responses into JSON.
- Validate extracted information using Pydantic.
- Compare the outputs of both prompting techniques.
- Save extraction and comparison results.
- Handle temporary API availability errors using automatic retries.

## 3. Technologies Used

- Python
- Google Gemini API
- Google GenAI Python SDK
- Python-dotenv
- Pydantic
- JSON
- Visual Studio Code

## 4. Project Structure

```text
Prompt-Engineering-Project-1/
│
├── dataset/
│   └── sample_emails.json
│
├── results/
│   ├── extraction_results.json
│   └── comparison_report.json
│
├── .env
├── .gitignore
├── extraction.py
├── main.py
├── prompts.py
├── validation.py
├── requirements.txt
└── README.md
```

Note: The `.env` file and `.venv` directory are excluded from GitHub using `.gitignore`.

## 5. Implementation

### Zero-Shot Extraction

Zero-Shot Prompting instructs the Gemini model to extract structured information without providing specific input/output examples.

The model extracts the following five fields:

1. `customer_name`
2. `order_number`
3. `complaint_type`
4. `severity_level`
5. `contact_phone`

### Few-Shot Extraction

Few-Shot Prompting provides three example customer complaint emails and their expected JSON outputs before processing a new email.

These examples guide the model towards a consistent output structure.

### Provisional Classification Rules

The project uses the following provisional complaint categories:

- `delivery_delay` – Delayed or missing delivery.
- `damaged_product` – Product received in damaged condition.
- `duplicate_payment` – Customer charged more than once.
- `other` – Any other complaint.

### Provisional Severity Mapping

- 1 – Low
- 2 – Medium
- 3 – High
- Delivery delays and damaged products are assigned severity 2.
- Duplicate payments are assigned severity 3.
- Other complaints are assessed based on the issue.

**Note:** These complaint categories and severity mappings are project assumptions. They have not been confirmed as official DecodeLabs classification rules.

### Strict Delimiters

The prompts use the following delimiters to separate customer email content from instructions:

- `<<<EMAIL_START>>>`
- `<<<EMAIL_END>>>`

This helps distinguish the input email from the extraction instructions.

### JSON Conversion

Gemini responses are requested in JSON format using the response MIME type `application/json`.

The responses are converted into Python dictionaries using JSON parsing.

### Pydantic Validation

Pydantic validates the extracted information using a defined data model.

The validation includes:

- Checking the five expected field names and their data types.
- Allowing `None` for missing information.
- Rejecting unexpected additional fields.

### Gemini API Configuration

The project uses the Gemini model `gemini-3.5-flash-lite`.

The API is configured with a temperature of 0 to encourage consistent outputs.

Automatic retry handling is implemented for temporary 503 UNAVAILABLE errors.

## 6. Gemini API Configuration

The project uses a Gemini API key stored securely in a `.env` file.

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_actual_api_key
```

Never upload your actual API key to GitHub.

## 7. Installation and Execution

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Prompt-Engineering-Project-1
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the API key

Create a `.env` file in the project root and add your Gemini API key.

### Step 6: Run the project

```bash
python main.py
```

## 8. Output and Results

The project processes three sample customer complaint emails using both Zero-Shot and Few-Shot prompting techniques.

The extraction results are saved in:

`results/extraction_results.json`

The comparison report is saved in:

`results/comparison_report.json`

### Final Comparison Results

| Metric | Result |
|---|---:|
| Total emails processed | 3 |
| Total fields compared | 15 |
| Matching fields | 15 |
| Non-matching fields | 0 |
| Exact agreement | 100% |

Both prompting techniques produced matching values across all 15 compared fields in the final successful run.

The comparison measures exact agreement between Zero-Shot and Few-Shot outputs. This does not establish 100% extraction accuracy. Evaluation against independently verified reference answers would be required to measure actual accuracy.

## 9. Conclusion

This project demonstrates the use of Generative AI and Prompt Engineering to extract structured information from customer complaint emails.

Both Zero-Shot and Few-Shot prompting techniques were implemented using the Gemini API. Strict delimiters, JSON output formatting, Pydantic validation, temperature control, automatic retries, automated comparison, and result storage were also implemented.

The project provides a foundation for evaluating different prompting strategies in structured information extraction tasks.

---

**Project:** DecodeLabs – Prompt Engineering Project 1

**Language:** Python

**AI Model:** Google Gemini (`gemini-3.5-flash-lite`)