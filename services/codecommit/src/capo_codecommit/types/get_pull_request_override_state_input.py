"""Generated from Smithy shape ``com.amazonaws.codecommit#GetPullRequestOverrideStateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.pull_request_id
    import capo_codecommit.types.revision_id


class GetPullRequestOverrideStateInput(TypedDict, closed=True):
    pull_request_id: "capo_codecommit.types.pull_request_id.PullRequestId"
    """<p>The ID of the pull request for which you want to get information about whether approval rules have been set aside (overridden).</p>"""
    revision_id: "capo_codecommit.types.revision_id.RevisionId"
    """<p>The system-generated ID of the revision for the pull request. To retrieve the most recent revision ID, use <a>GetPullRequest</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetPullRequestOverrideStateInput) -> dict:
    out: dict = {}
    out["pullRequestId"] = value["pull_request_id"]
    out["revisionId"] = value["revision_id"]
    return out
