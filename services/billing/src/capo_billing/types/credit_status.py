"""Generated from Smithy shape ``com.amazonaws.billing#CreditStatus``."""

from typing import Literal, TypeAlias, cast

CreditStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> CreditStatus:
    return cast(CreditStatus, data)
