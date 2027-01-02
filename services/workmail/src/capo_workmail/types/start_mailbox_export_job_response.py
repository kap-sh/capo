"""Generated from Smithy shape ``com.amazonaws.workmail#StartMailboxExportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.mailbox_export_job_id


class StartMailboxExportJobResponse(TypedDict, closed=True):
    job_id: NotRequired["capo_workmail.types.mailbox_export_job_id.MailboxExportJobId"]
    """<p>The job ID.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartMailboxExportJobResponse:
    out: StartMailboxExportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    return out
