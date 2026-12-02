"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SearchEngagementScore``."""

from typing import Literal, TypeAlias, cast

"""<p>A score that AWS assigns to show how likely an opportunity is to succeed. Valid values are <code>High</code>, <code>Medium</code>, and <code>Low</code>.</p>"""
SearchEngagementScore: TypeAlias = Literal[
    "High",
    "Medium",
    "Low",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: SearchEngagementScore) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> SearchEngagementScore:
    return cast(SearchEngagementScore, data)
