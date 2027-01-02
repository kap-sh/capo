"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementSortName``."""

from typing import Literal, TypeAlias

"""<p>The name of the field that sorts a list of engagements. The only valid value is <code>CreatedDate</code>.</p>"""
EngagementSortName: TypeAlias = Literal["CreatedDate",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EngagementSortName) -> str:
    return value
