"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementGroupSortName``."""

from typing import Literal, TypeAlias

"""<p>The engagement group fields that you can sort on in <code>ListEngagementGroups</code>.</p>"""
EngagementGroupSortName: TypeAlias = Literal[
    "Count",
    "UpdatedAt",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EngagementGroupSortName) -> str:
    return value
