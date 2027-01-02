"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#ExecutionStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_bcm_data_exports.types.execution_status_code
    import capo_bcm_data_exports.types.execution_status_reason


class ExecutionStatus(TypedDict, closed=True):
    status_code: NotRequired[
        "capo_bcm_data_exports.types.execution_status_code.ExecutionStatusCode"
    ]
    """<p>The code for the status of the execution.</p>"""
    status_reason: NotRequired[
        "capo_bcm_data_exports.types.execution_status_reason.ExecutionStatusReason"
    ]
    """<p>The reason for the failed status.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The time when the execution was created.</p>"""
    completed_at: NotRequired["datetime.datetime"]
    """<p>The time when the execution was completed.</p>"""
    last_updated_at: NotRequired["datetime.datetime"]
    """<p>The time when the execution was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExecutionStatus:
    out: ExecutionStatus = {}  # type: ignore[typeddict-item]
    if data.get("StatusCode") is not None:
        import capo_bcm_data_exports.types.execution_status_code

        out["status_code"] = (
            capo_bcm_data_exports.types.execution_status_code._deserialize_aws_json_1_1(
                data["StatusCode"]
            )
        )
    if data.get("StatusReason") is not None:
        import capo_bcm_data_exports.types.execution_status_reason

        out["status_reason"] = (
            capo_bcm_data_exports.types.execution_status_reason._deserialize_aws_json_1_1(
                data["StatusReason"]
            )
        )
    if data.get("CreatedAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["CreatedAt"].replace("Z", "+00:00")
        )
    if data.get("CompletedAt") is not None:
        import datetime

        out["completed_at"] = datetime.datetime.fromisoformat(
            data["CompletedAt"].replace("Z", "+00:00")
        )
    if data.get("LastUpdatedAt") is not None:
        import datetime

        out["last_updated_at"] = datetime.datetime.fromisoformat(
            data["LastUpdatedAt"].replace("Z", "+00:00")
        )
    return out
