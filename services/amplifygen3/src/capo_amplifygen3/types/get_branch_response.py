"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetBranchResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.branch_arn
    import capo_amplifygen3.types.branch_backend
    import capo_amplifygen3.types.branch_name
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.git_branch_name
    import capo_amplifygen3.types.restore_source_branch


class GetBranchResponse(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    branch_name: "capo_amplifygen3.types.branch_name.BranchName"
    """<p>The name of the branch.</p>"""
    branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn"
    """<p>The Amazon Resource Name (ARN) of the branch.</p>"""
    git_branch_name: NotRequired["capo_amplifygen3.types.git_branch_name.GitBranchName"]
    """<p>The name of the Git branch that the branch was created for. Present only for a branch that was created for a Git branch.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the branch was created. The value is in ISO-8601 format.</p>"""
    backend: NotRequired["capo_amplifygen3.types.branch_backend.BranchBackend"]
    """<p>The backend of the branch. If Amplify can't read the state of the backend, the request fails.</p>"""
    source_branch: NotRequired[
        "capo_amplifygen3.types.restore_source_branch.RestoreSourceBranch"
    ]
    """<p>The branch that this branch was restored from, and the point in time it was restored to. Present only for a branch that was created by RestoreBranch.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetBranchResponse) -> dict:
    out: dict = {}
    out["AppName"] = value["app_name"]
    out["EnvironmentName"] = value["environment_name"]
    out["BranchName"] = value["branch_name"]
    out["BranchArn"] = value["branch_arn"]
    if "git_branch_name" in value:
        out["GitBranchName"] = value["git_branch_name"]
    import capo_amplifygen3.types._prelude.timestamp

    out["CreatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "backend" in value:
        import capo_amplifygen3.types.branch_backend

        out["Backend"] = capo_amplifygen3.types.branch_backend.serialize_json(
            value["backend"]
        )
    if "source_branch" in value:
        import capo_amplifygen3.types.restore_source_branch

        out["SourceBranch"] = (
            capo_amplifygen3.types.restore_source_branch.serialize_json(
                value["source_branch"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetBranchResponse:
    out: GetBranchResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    else:
        out["environment_name"] = ""
    if data.get("BranchName") is not None:
        out["branch_name"] = data["BranchName"]
    else:
        out["branch_name"] = ""
    if data.get("BranchArn") is not None:
        out["branch_arn"] = data["BranchArn"]
    else:
        out["branch_arn"] = ""
    if data.get("GitBranchName") is not None:
        out["git_branch_name"] = data["GitBranchName"]
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Backend") is not None:
        import capo_amplifygen3.types.branch_backend

        out["backend"] = capo_amplifygen3.types.branch_backend.deserialize_json(
            data["Backend"]
        )
    if data.get("SourceBranch") is not None:
        import capo_amplifygen3.types.restore_source_branch

        out["source_branch"] = (
            capo_amplifygen3.types.restore_source_branch.deserialize_json(
                data["SourceBranch"]
            )
        )
    return out
