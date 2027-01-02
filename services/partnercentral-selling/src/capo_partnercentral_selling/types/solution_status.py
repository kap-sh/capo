"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SolutionStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a partner solution. <code>Active</code> means the solution is available, <code>Inactive</code> means it is no longer available, and <code>Draft</code> means it isn't published yet.</p>"""
SolutionStatus: TypeAlias = Literal[
    "Active",
    "Inactive",
    "Draft",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SolutionStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> SolutionStatus:
    return cast(SolutionStatus, data)
