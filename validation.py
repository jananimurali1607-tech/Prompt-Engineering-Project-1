from pydantic import BaseModel, Field, ConfigDict


class ComplaintExtraction(BaseModel):

    model_config = ConfigDict(extra="forbid")

    customer_name: str | None = Field(default=None)
    order_number: str | None = Field(default=None)
    complaint_type: str | None = Field(default=None)
    severity_level: int | None = Field(default=None)
    contact_phone: str | None = Field(default=None)


def validate_extraction(data: dict):

    try:
        validated_data = ComplaintExtraction(**data)
        return validated_data.model_dump()

    except Exception as e:
        print("Validation error:", e)
        return None
