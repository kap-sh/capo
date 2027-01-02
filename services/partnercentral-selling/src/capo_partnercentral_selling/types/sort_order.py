"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SortOrder``."""

from typing import Literal, TypeAlias

"""<p>The direction of a sort. Valid values are <code>ASCENDING</code> and <code>DESCENDING</code>.</p>"""
SortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SortOrder) -> str:
    return value
