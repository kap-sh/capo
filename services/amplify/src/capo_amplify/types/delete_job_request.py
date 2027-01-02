"""Generated from Smithy shape ``com.amazonaws.amplify#DeleteJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.app_id
    import capo_amplify.types.branch_name
    import capo_amplify.types.job_id


class DeleteJobRequest(TypedDict, closed=True):
    app_id: "capo_amplify.types.app_id.AppId"
    """<p> The unique ID for an Amplify app. </p>"""
    branch_name: "capo_amplify.types.branch_name.BranchName"
    """<p>The name of the branch to use for the job. </p>"""
    job_id: "capo_amplify.types.job_id.JobId"
    """<p> The unique ID for the job. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteJobRequest) -> dict:
    out: dict = {}
    return out
