"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeleteBranchRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.branch_name
    import capo_amplifygen3.types.environment_name


class DeleteBranchRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    branch_name: "capo_amplifygen3.types.branch_name.BranchName"
    """<p>The name of the branch to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteBranchRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteBranchRequest:
    out: DeleteBranchRequest = {}  # type: ignore[typeddict-item]
    return out
