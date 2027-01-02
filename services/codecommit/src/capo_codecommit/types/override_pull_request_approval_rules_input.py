"""Generated from Smithy shape ``com.amazonaws.codecommit#OverridePullRequestApprovalRulesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.override_status
    import capo_codecommit.types.pull_request_id
    import capo_codecommit.types.revision_id


class OverridePullRequestApprovalRulesInput(TypedDict, closed=True):
    pull_request_id: "capo_codecommit.types.pull_request_id.PullRequestId"
    """<p>The system-generated ID of the pull request for which you want to override all approval rule requirements. To get this information, use <a>GetPullRequest</a>.</p>"""
    revision_id: "capo_codecommit.types.revision_id.RevisionId"
    """<p>The system-generated ID of the most recent revision of the pull request. You cannot override approval rules for anything but the most recent revision of a pull request. To get the revision ID, use GetPullRequest.</p>"""
    override_status: "capo_codecommit.types.override_status.OverrideStatus"
    """<p>Whether you want to set aside approval rule requirements for the pull request (OVERRIDE) or revoke a previous override and apply approval rule requirements (REVOKE). REVOKE status is not stored.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OverridePullRequestApprovalRulesInput) -> dict:
    out: dict = {}
    out["pullRequestId"] = value["pull_request_id"]
    out["revisionId"] = value["revision_id"]
    import capo_codecommit.types.override_status

    out["overrideStatus"] = (
        capo_codecommit.types.override_status._serialize_aws_json_1_1(
            value["override_status"]
        )
    )
    return out
