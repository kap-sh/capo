"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementGroupSortName``."""

from typing import Literal, TypeAlias, cast

"""<p>The engagement group fields that you can sort on in <code>ListEngagementGroups</code>.</p>"""
EngagementGroupSortName: TypeAlias = Literal[
    "Count",
    "UpdatedAt",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EngagementGroupSortName) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> EngagementGroupSortName:
    return cast(EngagementGroupSortName, data)
