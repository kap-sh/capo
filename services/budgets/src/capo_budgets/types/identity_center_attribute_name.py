"""Generated from Smithy shape ``com.amazonaws.budgets#IdentityCenterAttributeName``."""

from typing import Literal, TypeAlias, cast

"""<p>The name of an IAM Identity Center user attribute.</p>"""
IdentityCenterAttributeName: TypeAlias = Literal[
    "organization",
    "division",
    "department",
    "costCenter",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IdentityCenterAttributeName) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> IdentityCenterAttributeName:
    return cast(IdentityCenterAttributeName, data)
