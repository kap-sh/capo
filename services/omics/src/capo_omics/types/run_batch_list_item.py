"""Generated from Smithy shape ``com.amazonaws.omics#RunBatchListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.run_arn
    import capo_omics.types.run_id
    import capo_omics.types.run_setting_id
    import capo_omics.types.run_uuid
    import capo_omics.types.submission_failure_message
    import capo_omics.types.submission_failure_reason
    import capo_omics.types.submission_status


class RunBatchListItem(TypedDict, closed=True):
    run_setting_id: NotRequired["capo_omics.types.run_setting_id.RunSettingId"]
    """<p>The customer-provided identifier for the run configuration. Use this to correlate results back to the input configuration provided in <code>inlineSettings</code> or <code>s3UriSettings</code>.</p>"""
    run_id: NotRequired["capo_omics.types.run_id.RunId"]
    """<p>The HealthOmics-generated identifier for the workflow run. Empty if submission failed.</p>"""
    run_internal_uuid: NotRequired["capo_omics.types.run_uuid.RunUuid"]
    """<p>The universally unique identifier (UUID) for the run.</p>"""
    run_arn: NotRequired["capo_omics.types.run_arn.RunArn"]
    """<p>The unique ARN of the workflow run.</p>"""
    submission_status: NotRequired[
        "capo_omics.types.submission_status.SubmissionStatus"
    ]
    """<p>The submission outcome for this run.</p>"""
    submission_failure_reason: NotRequired[
        "capo_omics.types.submission_failure_reason.SubmissionFailureReason"
    ]
    """<p>The error category for a failed submission. See the run-level failure table in the HealthOmics User Guide for details on each value.</p>"""
    submission_failure_message: NotRequired[
        "capo_omics.types.submission_failure_message.SubmissionFailureMessage"
    ]
    """<p>A detailed message describing the submission failure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RunBatchListItem:
    out: RunBatchListItem = {}  # type: ignore[typeddict-item]
    if data.get("runSettingId") is not None:
        out["run_setting_id"] = data["runSettingId"]
    if data.get("runId") is not None:
        out["run_id"] = data["runId"]
    if data.get("runInternalUuid") is not None:
        out["run_internal_uuid"] = data["runInternalUuid"]
    if data.get("runArn") is not None:
        out["run_arn"] = data["runArn"]
    if data.get("submissionStatus") is not None:
        out["submission_status"] = data["submissionStatus"]
    if data.get("submissionFailureReason") is not None:
        out["submission_failure_reason"] = data["submissionFailureReason"]
    if data.get("submissionFailureMessage") is not None:
        out["submission_failure_message"] = data["submissionFailureMessage"]
    return out
