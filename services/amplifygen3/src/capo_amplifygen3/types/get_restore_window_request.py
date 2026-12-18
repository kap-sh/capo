"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetRestoreWindowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.branch_arn


class GetRestoreWindowRequest(TypedDict, closed=True):
    branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn"
    """<p>The Amazon Resource Name (ARN) of the production branch of the Production environment. Other branches can't be restored.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRestoreWindowRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRestoreWindowRequest:
    out: GetRestoreWindowRequest = {}  # type: ignore[typeddict-item]
    if data.get("BranchArn") is not None:
        out["branch_arn"] = data["BranchArn"]
    else:
        out["branch_arn"] = ""
    return out
