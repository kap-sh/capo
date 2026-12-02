"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RestoreBranchResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.branch_arn


class RestoreBranchResponse(TypedDict, closed=True):
    branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn"
    """<p>The Amazon Resource Name (ARN) of the new branch that contains the restored data.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RestoreBranchResponse) -> dict:
    out: dict = {}
    out["BranchArn"] = value["branch_arn"]
    return out


def deserialize_json(data: dict) -> RestoreBranchResponse:
    out: RestoreBranchResponse = {}  # type: ignore[typeddict-item]
    if data.get("BranchArn") is not None:
        out["branch_arn"] = data["BranchArn"]
    else:
        out["branch_arn"] = ""
    return out
