"""Generated from Smithy shape ``com.amazonaws.budgets#SpendAttribution``."""

from typing import Literal, TypeAlias, cast

"""<p>The kind of principal whose spend counts toward a budget. Valid values are <code>IDENTITY_CENTER_USER</code> and <code>IAM_PRINCIPAL</code>.</p>"""
SpendAttribution: TypeAlias = Literal[
    "IDENTITY_CENTER_USER",
    "IAM_PRINCIPAL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SpendAttribution) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> SpendAttribution:
    return cast(SpendAttribution, data)
