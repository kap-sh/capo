"""Generated from Smithy shape ``com.amazonaws.sagemaker#LastUpdateStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.last_update_status_value


class LastUpdateStatus(TypedDict, closed=True):
    status: NotRequired[
        "capo_sagemaker.types.last_update_status_value.LastUpdateStatusValue"
    ]
    """<p>A value that indicates whether the update was made successful.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>If the update wasn't successful, indicates the reason why it failed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LastUpdateStatus:
    out: LastUpdateStatus = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker.types.last_update_status_value

        out["status"] = (
            capo_sagemaker.types.last_update_status_value._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out
