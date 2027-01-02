"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SortableField``."""

from typing import Literal, TypeAlias

"""<p>The fields that you can sort customer accounts by.</p>"""
SortableField: TypeAlias = Literal[
    "COMPANY_NAME",
    "CREATED_DATE",
    "LAST_MODIFIED_DATE",
    "MARKETPLACE_ENGAGEMENT_SCORE",
    "SOLUTION_SCORE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SortableField) -> str:
    return value
