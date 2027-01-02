"""Generated from Smithy shape ``com.amazonaws.mailmanager#ExportStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_mailmanager.types.error_message
    import capo_mailmanager.types.export_state


class ExportStatus(TypedDict, closed=True):
    submission_timestamp: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the export job was submitted.</p>"""
    completion_timestamp: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the export job completed (if finished).</p>"""
    state: NotRequired["capo_mailmanager.types.export_state.ExportState"]
    """<p>The current state of the export job.</p>"""
    error_message: NotRequired["capo_mailmanager.types.error_message.ErrorMessage"]
    """<p>An error message if the export job failed.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ExportStatus:
    out: ExportStatus = {}  # type: ignore[typeddict-item]
    if data.get("SubmissionTimestamp") is not None:
        import capo_mailmanager.types._prelude.timestamp

        out["submission_timestamp"] = (
            capo_mailmanager.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["SubmissionTimestamp"]
            )
        )
    if data.get("CompletionTimestamp") is not None:
        import capo_mailmanager.types._prelude.timestamp

        out["completion_timestamp"] = (
            capo_mailmanager.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["CompletionTimestamp"]
            )
        )
    if data.get("State") is not None:
        import capo_mailmanager.types.export_state

        out["state"] = capo_mailmanager.types.export_state._deserialize_aws_json_1_0(
            data["State"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ExportStatus:
    out: ExportStatus = {}  # type: ignore[typeddict-item]
    if data.get("SubmissionTimestamp") is not None:
        import capo_mailmanager.types._prelude.timestamp

        out["submission_timestamp"] = (
            capo_mailmanager.types._prelude.timestamp._deserialize_cbor(
                data["SubmissionTimestamp"]
            )
        )
    if data.get("CompletionTimestamp") is not None:
        import capo_mailmanager.types._prelude.timestamp

        out["completion_timestamp"] = (
            capo_mailmanager.types._prelude.timestamp._deserialize_cbor(
                data["CompletionTimestamp"]
            )
        )
    if data.get("State") is not None:
        import capo_mailmanager.types.export_state

        out["state"] = capo_mailmanager.types.export_state._deserialize_cbor(
            data["State"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
