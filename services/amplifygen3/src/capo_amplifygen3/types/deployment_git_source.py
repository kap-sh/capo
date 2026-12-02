"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentGitSource``."""

from typing_extensions import NotRequired, TypedDict


class DeploymentGitSource(TypedDict, closed=True):
    git_ref: "str"
    """<p>The Git reference to deploy, such as a branch or tag.</p>"""
    repository_url: "str"
    """<p>The URL of the source repository.</p>"""
    commit_id: NotRequired["str"]
    """<p>The commit ID of the source.</p>"""
    commit_message: NotRequired["str"]
    """<p>The commit message of the source.</p>"""
    author: NotRequired["str"]
    """<p>The author of the commit.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentGitSource) -> dict:
    out: dict = {}
    out["GitRef"] = value["git_ref"]
    out["RepositoryUrl"] = value["repository_url"]
    if "commit_id" in value:
        out["CommitId"] = value["commit_id"]
    if "commit_message" in value:
        out["CommitMessage"] = value["commit_message"]
    if "author" in value:
        out["Author"] = value["author"]
    return out


def deserialize_json(data: dict) -> DeploymentGitSource:
    out: DeploymentGitSource = {}  # type: ignore[typeddict-item]
    if data.get("GitRef") is not None:
        out["git_ref"] = data["GitRef"]
    else:
        out["git_ref"] = ""
    if data.get("RepositoryUrl") is not None:
        out["repository_url"] = data["RepositoryUrl"]
    else:
        out["repository_url"] = ""
    if data.get("CommitId") is not None:
        out["commit_id"] = data["CommitId"]
    if data.get("CommitMessage") is not None:
        out["commit_message"] = data["CommitMessage"]
    if data.get("Author") is not None:
        out["author"] = data["Author"]
    return out
