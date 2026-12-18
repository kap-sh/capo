"""Generated from Smithy shape ``com.amazonaws.s3control#UpdateJobStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.account_id
    import capo_s3_control.types.job_id
    import capo_s3_control.types.job_status_update_reason
    import capo_s3_control.types.requested_job_status


class UpdateJobStatusRequest(TypedDict, closed=True):
    account_id: "capo_s3_control.types.account_id.AccountId"
    """<p>The Amazon Web Services account ID associated with the S3 Batch Operations job.</p>"""
    job_id: "capo_s3_control.types.job_id.JobId"
    """<p>The ID of the job whose status you want to update.</p>"""
    requested_job_status: (
        "capo_s3_control.types.requested_job_status.RequestedJobStatus"
    )
    """<p>The status that you want to move the specified job to.</p>"""
    status_update_reason: NotRequired[
        "capo_s3_control.types.job_status_update_reason.JobStatusUpdateReason"
    ]
    """<p>A description of the reason why you want to change the specified job's status. This field can be any string up to the maximum length.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: UpdateJobStatusRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> UpdateJobStatusRequest:
    out: UpdateJobStatusRequest = {}  # type: ignore[typeddict-item]
    child_job_id = el.find("JobId")
    if child_job_id is not None:
        out["job_id"] = str(child_job_id.text or "")
    else:
        out["job_id"] = ""
    child_requested_job_status = el.find("RequestedJobStatus")
    if child_requested_job_status is not None:
        import capo_s3_control.types.requested_job_status

        out["requested_job_status"] = (
            capo_s3_control.types.requested_job_status.deserialize_xml(
                child_requested_job_status
            )
        )
    else:
        import typing

        out["requested_job_status"] = typing.cast(
            "capo_s3_control.types.requested_job_status.RequestedJobStatus", ""
        )
    child_status_update_reason = el.find("StatusUpdateReason")
    if child_status_update_reason is not None:
        out["status_update_reason"] = str(child_status_update_reason.text or "")
    return out
