"""Generated from Smithy shape ``com.amazonaws.continuum#GitLabTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.ccv_git_lab_target_path
    import capo_continuum.types.delivery_git_commit_sha
    import capo_continuum.types.delivery_pull_request_number
    import capo_continuum.types.git_lab_merge_request_uri


class GitLabTarget(TypedDict, closed=True):
    project_path: "capo_continuum.types.ccv_git_lab_target_path.CcvGitLabTargetPath"
    """<p>The project's full path (for example <code>group/subgroup/project</code>) as the Build recorded it.</p>"""
    merge_request_number: NotRequired[
        "capo_continuum.types.delivery_pull_request_number.DeliveryPullRequestNumber"
    ]
    """<p>Project-scoped merge request number assigned by GitLab (the <code>!N</code> it shows; its API calls it the IID).</p>"""
    merge_request_uri: NotRequired[
        "capo_continuum.types.git_lab_merge_request_uri.GitLabMergeRequestUri"
    ]
    """<p>Canonical HTTPS URL returned by GitLab for the opened merge request. Absent until publication has returned a merge request.</p>"""
    head_sha: NotRequired[
        "capo_continuum.types.delivery_git_commit_sha.DeliveryGitCommitSha"
    ]
    """<p>The head commit SHA of the merge request. Absent until the merge request is opened.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GitLabTarget) -> dict:
    out: dict = {}
    out["projectPath"] = value["project_path"]
    if "merge_request_number" in value:
        out["mergeRequestNumber"] = value["merge_request_number"]
    if "merge_request_uri" in value:
        out["mergeRequestUri"] = value["merge_request_uri"]
    if "head_sha" in value:
        out["headSha"] = value["head_sha"]
    return out


def deserialize_json(data: dict) -> GitLabTarget:
    out: GitLabTarget = {}  # type: ignore[typeddict-item]
    if data.get("projectPath") is not None:
        out["project_path"] = data["projectPath"]
    else:
        out["project_path"] = ""
    if data.get("mergeRequestNumber") is not None:
        out["merge_request_number"] = data["mergeRequestNumber"]
    if data.get("mergeRequestUri") is not None:
        out["merge_request_uri"] = data["mergeRequestUri"]
    if data.get("headSha") is not None:
        out["head_sha"] = data["headSha"]
    return out
