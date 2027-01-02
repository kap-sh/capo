"""Generated from Smithy shape ``com.amazonaws.billing#SearchOption``."""

from typing import Literal, TypeAlias

SearchOption: TypeAlias = Literal["STARTS_WITH",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SearchOption) -> str:
    return value
