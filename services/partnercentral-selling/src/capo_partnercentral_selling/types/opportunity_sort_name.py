"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySortName``."""

from typing import Literal, TypeAlias

"""<p>The name of the field that sorts a list of opportunities.</p>"""
OpportunitySortName: TypeAlias = Literal[
    "LastModifiedDate",
    "Identifier",
    "CustomerCompanyName",
    "CreatedDate",
    "TargetCloseDate",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OpportunitySortName) -> str:
    return value
