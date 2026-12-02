"""Generated from Smithy shape ``com.amazonaws.budgets#SpendPrincipalType``."""

from typing import Literal, TypeAlias, cast

"""<p>The kind of principal that you can query spend for.</p>"""
SpendPrincipalType: TypeAlias = Literal[
    "IDENTITY_CENTER_USER",
    "IAM_PRINCIPAL",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SpendPrincipalType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SpendPrincipalType:
    return cast(SpendPrincipalType, data)
