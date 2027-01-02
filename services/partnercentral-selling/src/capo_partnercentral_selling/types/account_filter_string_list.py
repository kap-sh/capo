"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AccountFilterStringList``."""

from typing import TypeAlias

AccountFilterStringList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AccountFilterStringList) -> list:
    return list(value)
