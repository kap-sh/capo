"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#InitializeClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.cluster_state
    import capo_cloudhsm_v2.types.state_message


class InitializeClusterResponse(TypedDict, closed=True):
    state: NotRequired["capo_cloudhsm_v2.types.cluster_state.ClusterState"]
    """<p>The cluster's state.</p>"""
    state_message: NotRequired["capo_cloudhsm_v2.types.state_message.StateMessage"]
    """<p>A description of the cluster's state.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InitializeClusterResponse:
    out: InitializeClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_cloudhsm_v2.types.cluster_state

        out["state"] = capo_cloudhsm_v2.types.cluster_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("StateMessage") is not None:
        out["state_message"] = data["StateMessage"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> InitializeClusterResponse:
    out: InitializeClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_cloudhsm_v2.types.cluster_state

        out["state"] = capo_cloudhsm_v2.types.cluster_state._deserialize_cbor(
            data["State"]
        )
    if data.get("StateMessage") is not None:
        out["state_message"] = data["StateMessage"]
    return out
