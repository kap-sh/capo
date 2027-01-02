"""Generated from Smithy shape ``com.amazonaws.amplify#StartJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.app_id
    import capo_amplify.types.branch_name
    import capo_amplify.types.commit_id
    import capo_amplify.types.commit_message
    import capo_amplify.types.commit_time
    import capo_amplify.types.job_id
    import capo_amplify.types.job_reason
    import capo_amplify.types.job_type


class StartJobRequest(TypedDict, closed=True):
    app_id: "capo_amplify.types.app_id.AppId"
    """<p>The unique ID for an Amplify app. </p>"""
    branch_name: "capo_amplify.types.branch_name.BranchName"
    """<p>The name of the branch to use for the job. </p>"""
    job_id: NotRequired["capo_amplify.types.job_id.JobId"]
    """<p>The unique ID for an existing job. This is required if the value of <code>jobType</code> is <code>RETRY</code>. </p>"""
    job_type: "capo_amplify.types.job_type.JobType"
    """<p>Describes the type for the job. The job type <code>RELEASE</code> starts a new job with the latest change from the specified branch. This value is available only for apps that are connected to a repository. </p> <p>The job type <code>RETRY</code> retries an existing job. If the job type value is <code>RETRY</code>, the <code>jobId</code> is also required. </p>"""
    job_reason: NotRequired["capo_amplify.types.job_reason.JobReason"]
    """<p>A descriptive reason for starting the job.</p>"""
    commit_id: NotRequired["capo_amplify.types.commit_id.CommitId"]
    """<p> The commit ID from a third-party repository provider for the job. </p>"""
    commit_message: NotRequired["capo_amplify.types.commit_message.CommitMessage"]
    """<p> The commit message from a third-party repository provider for the job. </p>"""
    commit_time: NotRequired["capo_amplify.types.commit_time.CommitTime"]
    """<p> The commit date and time for the job. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartJobRequest) -> dict:
    out: dict = {}
    if "job_id" in value:
        out["jobId"] = value["job_id"]
    import capo_amplify.types.job_type

    out["jobType"] = capo_amplify.types.job_type._serialize_json(value["job_type"])
    if "job_reason" in value:
        out["jobReason"] = value["job_reason"]
    if "commit_id" in value:
        out["commitId"] = value["commit_id"]
    if "commit_message" in value:
        out["commitMessage"] = value["commit_message"]
    if "commit_time" in value:
        import capo_amplify.types.commit_time

        out["commitTime"] = capo_amplify.types.commit_time._serialize_json(
            value["commit_time"]
        )
    return out
