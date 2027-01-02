"""Generated from Smithy shape ``com.amazonaws.opensearchmemory#SortOrder``."""

from typing import Literal, TypeAlias

"""<p>Sort direction for time-ordered listings.</p>"""
SortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SortOrder) -> str:
    return value
