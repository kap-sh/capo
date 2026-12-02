"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeRemediationTaskDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.code_remediation_job_status


class CodeRemediationTaskDetails(TypedDict, closed=True):
    repo_name: NotRequired["str"]
    """<p>The name of an associated repository where the remediation was applied.</p>"""
    code_diff_link: NotRequired["str"]
    """<p>The link to the code diff for the remediation.</p>"""
    pull_request_link: NotRequired["str"]
    """<p>The link to the pull request created for the remediation.</p>"""
    status: NotRequired[
        "capo_securityagent.types.code_remediation_job_status.CodeRemediationJobStatus"
    ]
    """<p>The current status of the code remediation task for the particular repository.</p>"""
    status_code: NotRequired["str"]
    """<p>A category classifier if a repository's code remediation fails.</p>"""
    status_reason: NotRequired["str"]
    """<p>A descriptive reason when a repository's code remediation fails.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CodeRemediationTaskDetails) -> dict:
    out: dict = {}
    if "repo_name" in value:
        out["repoName"] = value["repo_name"]
    if "code_diff_link" in value:
        out["codeDiffLink"] = value["code_diff_link"]
    if "pull_request_link" in value:
        out["pullRequestLink"] = value["pull_request_link"]
    if "status" in value:
        import capo_securityagent.types.code_remediation_job_status

        out["status"] = (
            capo_securityagent.types.code_remediation_job_status.serialize_json(
                value["status"]
            )
        )
    if "status_code" in value:
        out["statusCode"] = value["status_code"]
    if "status_reason" in value:
        out["statusReason"] = value["status_reason"]
    return out


def deserialize_json(data: dict) -> CodeRemediationTaskDetails:
    out: CodeRemediationTaskDetails = {}  # type: ignore[typeddict-item]
    if data.get("repoName") is not None:
        out["repo_name"] = data["repoName"]
    if data.get("codeDiffLink") is not None:
        out["code_diff_link"] = data["codeDiffLink"]
    if data.get("pullRequestLink") is not None:
        out["pull_request_link"] = data["pullRequestLink"]
    if data.get("status") is not None:
        import capo_securityagent.types.code_remediation_job_status

        out["status"] = (
            capo_securityagent.types.code_remediation_job_status.deserialize_json(
                data["status"]
            )
        )
    if data.get("statusCode") is not None:
        out["status_code"] = data["statusCode"]
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out
