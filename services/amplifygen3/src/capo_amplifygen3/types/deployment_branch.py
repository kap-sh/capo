"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentBranch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.branch_arn
    import capo_amplifygen3.types.branch_name
    import capo_amplifygen3.types.deployment_branch_backend


class DeploymentBranch(TypedDict, closed=True):
    branch_name: "capo_amplifygen3.types.branch_name.BranchName"
    """<p>The name of the branch.</p>"""
    branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn"
    """<p>The Amazon Resource Name (ARN) of the branch.</p>"""
    backend: NotRequired[
        "capo_amplifygen3.types.deployment_branch_backend.DeploymentBranchBackend"
    ]
    """<p>The backend settings of the branch when the deployment ran.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentBranch) -> dict:
    out: dict = {}
    out["BranchName"] = value["branch_name"]
    out["BranchArn"] = value["branch_arn"]
    if "backend" in value:
        import capo_amplifygen3.types.deployment_branch_backend

        out["Backend"] = (
            capo_amplifygen3.types.deployment_branch_backend.serialize_json(
                value["backend"]
            )
        )
    return out


def deserialize_json(data: dict) -> DeploymentBranch:
    out: DeploymentBranch = {}  # type: ignore[typeddict-item]
    if data.get("BranchName") is not None:
        out["branch_name"] = data["BranchName"]
    else:
        out["branch_name"] = ""
    if data.get("BranchArn") is not None:
        out["branch_arn"] = data["BranchArn"]
    else:
        out["branch_arn"] = ""
    if data.get("Backend") is not None:
        import capo_amplifygen3.types.deployment_branch_backend

        out["backend"] = (
            capo_amplifygen3.types.deployment_branch_backend.deserialize_json(
                data["Backend"]
            )
        )
    return out
