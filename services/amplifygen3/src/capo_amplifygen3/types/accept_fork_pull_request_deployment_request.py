"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AcceptForkPullRequestDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.commit_sha
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.pull_request_number


class AcceptForkPullRequestDeploymentRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    commit_sha: "capo_amplifygen3.types.commit_sha.CommitSha"
    """<p>The full commit SHA in the forked-repository pull request to accept.</p>"""
    pull_request_number: NotRequired[
        "capo_amplifygen3.types.pull_request_number.PullRequestNumber"
    ]
    """<p>The number of the forked-repository pull request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AcceptForkPullRequestDeploymentRequest) -> dict:
    out: dict = {}
    out["EnvironmentName"] = value["environment_name"]
    out["CommitSha"] = value["commit_sha"]
    if "pull_request_number" in value:
        out["PullRequestNumber"] = value["pull_request_number"]
    return out


def deserialize_json(data: dict) -> AcceptForkPullRequestDeploymentRequest:
    out: AcceptForkPullRequestDeploymentRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    else:
        out["environment_name"] = ""
    if data.get("CommitSha") is not None:
        out["commit_sha"] = data["CommitSha"]
    else:
        out["commit_sha"] = ""
    if data.get("PullRequestNumber") is not None:
        out["pull_request_number"] = data["PullRequestNumber"]
    return out
