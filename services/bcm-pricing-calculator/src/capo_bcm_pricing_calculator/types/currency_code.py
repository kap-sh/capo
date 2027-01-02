"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#CurrencyCode``."""

from typing import Literal, TypeAlias, cast

CurrencyCode: TypeAlias = Literal["USD",]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> CurrencyCode:
    return cast(CurrencyCode, data)
