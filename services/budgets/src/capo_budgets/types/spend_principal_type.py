"""Generated from Smithy shape ``com.amazonaws.budgets#SpendPrincipalType``."""

from typing import Literal, TypeAlias

"""<p>The kind of principal that you can query spend for.</p>"""
SpendPrincipalType: TypeAlias = Literal[
    "IDENTITY_CENTER_USER",
    "IAM_PRINCIPAL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SpendPrincipalType) -> str:
    return value
