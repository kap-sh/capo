"""Generated from Smithy shape ``com.amazonaws.emr#ClusterStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.cluster_state
    import capo_emr.types.cluster_state_change_reason
    import capo_emr.types.cluster_timeline
    import capo_emr.types.error_detail_list


class ClusterStatus(TypedDict, closed=True):
    state: NotRequired["capo_emr.types.cluster_state.ClusterState"]
    """<p>The current state of the cluster.</p>"""
    state_change_reason: NotRequired[
        "capo_emr.types.cluster_state_change_reason.ClusterStateChangeReason"
    ]
    """<p>The reason for the cluster status change.</p>"""
    timeline: NotRequired["capo_emr.types.cluster_timeline.ClusterTimeline"]
    """<p>A timeline that represents the status of a cluster over the lifetime of the cluster.</p>"""
    error_details: NotRequired["capo_emr.types.error_detail_list.ErrorDetailList"]
    """<p>A list of tuples that provides information about the errors that caused a cluster to terminate. This structure can contain up to 10 different <code>ErrorDetail</code> tuples.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterStatus:
    out: ClusterStatus = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_emr.types.cluster_state

        out["state"] = capo_emr.types.cluster_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("StateChangeReason") is not None:
        import capo_emr.types.cluster_state_change_reason

        out["state_change_reason"] = (
            capo_emr.types.cluster_state_change_reason._deserialize_aws_json_1_1(
                data["StateChangeReason"]
            )
        )
    if data.get("Timeline") is not None:
        import capo_emr.types.cluster_timeline

        out["timeline"] = capo_emr.types.cluster_timeline._deserialize_aws_json_1_1(
            data["Timeline"]
        )
    if data.get("ErrorDetails") is not None:
        import capo_emr.types.error_detail_list

        out["error_details"] = (
            capo_emr.types.error_detail_list._deserialize_aws_json_1_1(
                data["ErrorDetails"]
            )
        )
    return out
