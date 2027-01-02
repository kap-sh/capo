"""Generated from Smithy shape ``com.amazonaws.devicefarm#RecurringChargeFrequency``."""

from typing import Literal, TypeAlias, cast

RecurringChargeFrequency: TypeAlias = Literal["MONTHLY",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> RecurringChargeFrequency:
    return cast(RecurringChargeFrequency, data)
