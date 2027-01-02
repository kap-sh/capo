"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#SavingsPlanArns``."""

from typing import TypeAlias

SavingsPlanArns: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SavingsPlanArns:
    return [item for item in data if item is not None]
