def create_zero_shot_prompt(email_text):

    prompt = """
You are a customer support data extraction assistant.

Your task is to extract structured information from customer emails.

Extract exactly these five fields:
1. customer_name
2. order_number
3. complaint_type
4. severity_level
5. contact_phone

PROVISIONAL CLASSIFICATION RULES:
- delivery_delay = Delayed or missing delivery.
- damaged_product = Product received in damaged condition.
- duplicate_payment = Customer was charged more than once.
- other = Any other complaint.

PROVISIONAL SEVERITY MAPPING:
- 1 = Low
- 2 = Medium
- 3 = High
- Delivery delays and damaged products = 2.
- Duplicate payments = 3.
- Other complaints = Assess based on the issue.

EXTRACTION RULES:
- Extract only information supported by the email.
- Never invent customer information.
- Return null when information is missing.
- Keep order numbers and phone numbers as strings.
- Return severity_level as a number or null.
- Use lowercase complaint category values.
- Return valid JSON only.
- Do not include explanations outside JSON.

CUSTOMER EMAIL:
<<<EMAIL_START>>>
{email_text}
<<<EMAIL_END>>>

Return exactly one JSON object.
"""

    return prompt.format(email_text=email_text)


def create_few_shot_prompt(email_text):

    prompt = """
You are a customer support data extraction assistant.

Extract exactly these five fields:
customer_name, order_number, complaint_type,
severity_level, contact_phone.

PROVISIONAL CLASSIFICATION RULES:
- delivery_delay = Delayed or missing delivery.
- damaged_product = Product received in damaged condition.
- duplicate_payment = Customer charged more than once.
- other = Any other complaint.

PROVISIONAL SEVERITY MAPPING:
- 1 = Low
- 2 = Medium
- 3 = High
- Delivery delays and damaged products = 2.
- Duplicate payments = 3.
- Other complaints = Assess based on the issue.

EXAMPLE 1:

Input:
<<<EMAIL_START>>>
My name is Arun. Order ORD11111.
My delivery is delayed. Phone: 9876543210.
<<<EMAIL_END>>>

Output:
{{
    "customer_name": "Arun",
    "order_number": "ORD11111",
    "complaint_type": "delivery_delay",
    "severity_level": 2,
    "contact_phone": "9876543210"
}}

EXAMPLE 2:

Input:
<<<EMAIL_START>>>
I am Priya. Order ORD22222.
My received product is damaged.
<<<EMAIL_END>>>

Output:
{{
    "customer_name": "Priya",
    "order_number": "ORD22222",
    "complaint_type": "damaged_product",
    "severity_level": 2,
    "contact_phone": null
}}

EXAMPLE 3:

Input:
<<<EMAIL_START>>>
Name: Kiran. Order ORD33333.
I was charged twice for my purchase.
<<<EMAIL_END>>>

Output:
{{
    "customer_name": "Kiran",
    "order_number": "ORD33333",
    "complaint_type": "duplicate_payment",
    "severity_level": 3,
    "contact_phone": null
}}

EXTRACTION RULES:
- Extract only information supported by the email.
- Never invent customer information.
- Return null for missing information.
- Keep order numbers and phone numbers as strings.
- Return severity_level as a number or null.
- Return lowercase complaint category values.
- Return valid JSON only.
- Do not include explanations outside JSON.

NOW ANALYZE THIS CUSTOMER EMAIL:

<<<EMAIL_START>>>
{email_text}
<<<EMAIL_END>>>

Return exactly one JSON object with the five required fields.
"""

    return prompt.format(email_text=email_text)