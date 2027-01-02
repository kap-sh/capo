"""Generated from Smithy shape ``com.amazonaws.emr#ClusterStateChangeReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.cluster_state_change_reason_code
    import capo_emr.types.string


class ClusterStateChangeReason(TypedDict, closed=True):
    code: NotRequired[
        "capo_emr.types.cluster_state_change_reason_code.ClusterStateChangeReasonCode"
    ]
    """<p>The programmatic code for the state change reason.</p>"""
    message: NotRequired["capo_emr.types.string.String"]
    """<p>The descriptive message for the state change reason.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterStateChangeReason:
    out: ClusterStateChangeReason = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_emr.types.cluster_state_change_reason_code

        out["code"] = (
            capo_emr.types.cluster_state_change_reason_code._deserialize_aws_json_1_1(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
