"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SortBy``."""

from typing import Literal, TypeAlias

"""<p>The name of the field that sorts a list of resource snapshot jobs. The only valid value is <code>CreatedDate</code>.</p>"""
SortBy: TypeAlias = Literal["CreatedDate",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SortBy) -> str:
    return value
