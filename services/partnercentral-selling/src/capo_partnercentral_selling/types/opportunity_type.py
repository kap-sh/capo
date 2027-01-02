"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunityType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of an opportunity. Valid values are <code>Net New Business</code>, <code>Flat Renewal</code>, and <code>Expansion</code>.</p>"""
OpportunityType: TypeAlias = Literal[
    "Net New Business",
    "Flat Renewal",
    "Expansion",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OpportunityType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> OpportunityType:
    return cast(OpportunityType, data)
