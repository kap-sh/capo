"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SalesInvolvementType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of AWS involvement in an opportunity. Valid values are <code>For Visibility Only</code> and <code>Co-Sell</code>.</p>"""
SalesInvolvementType: TypeAlias = Literal[
    "For Visibility Only",
    "Co-Sell",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SalesInvolvementType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> SalesInvolvementType:
    return cast(SalesInvolvementType, data)
