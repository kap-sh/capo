"""Generated from Smithy shape ``com.amazonaws.workmail#CancelMailboxExportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.idempotency_client_token
    import capo_workmail.types.mailbox_export_job_id
    import capo_workmail.types.organization_id


class CancelMailboxExportJobRequest(TypedDict, closed=True):
    client_token: "capo_workmail.types.idempotency_client_token.IdempotencyClientToken"
    """<p>The idempotency token for the client request.</p>"""
    job_id: "capo_workmail.types.mailbox_export_job_id.MailboxExportJobId"
    """<p>The job ID.</p>"""
    organization_id: "capo_workmail.types.organization_id.OrganizationId"
    """<p>The organization ID.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CancelMailboxExportJobRequest) -> dict:
    out: dict = {}
    out["ClientToken"] = value["client_token"]
    out["JobId"] = value["job_id"]
    out["OrganizationId"] = value["organization_id"]
    return out
