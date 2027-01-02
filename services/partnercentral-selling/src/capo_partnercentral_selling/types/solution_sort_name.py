"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SolutionSortName``."""

from typing import Literal, TypeAlias

"""<p>The name of the field that sorts a list of solutions.</p>"""
SolutionSortName: TypeAlias = Literal[
    "Identifier",
    "Name",
    "Status",
    "Category",
    "CreatedDate",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SolutionSortName) -> str:
    return value
