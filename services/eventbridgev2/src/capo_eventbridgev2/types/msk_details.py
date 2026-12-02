"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#MskDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.connectivity_state
    import capo_eventbridgev2.types.state_reason
    import capo_eventbridgev2.types.vpc_connection_arn


class MskDetails(TypedDict, closed=True):
    connectivity_state: NotRequired[
        "capo_eventbridgev2.types.connectivity_state.ConnectivityState"
    ]
    """<p>Provisioning state of the connectivity EventBridge sets up to the cluster. Distinct from the subscriber's State, which the customer controls.</p>"""
    state_reason: NotRequired["capo_eventbridgev2.types.state_reason.StateReason"]
    """<p>Why provisioning failed. Present only when ConnectivityState is PROVISION_FAILED.</p>"""
    vpc_connection_arn: NotRequired[
        "capo_eventbridgev2.types.vpc_connection_arn.VpcConnectionArn"
    ]
    """<p>ARN of the VPC connection EventBridge uses to reach the cluster. Present only for PRIVATE connectivity, once the connection exists. It is the connection the cluster owner sees through the MSK ListClientVpcConnections API.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MskDetails) -> dict:
    out: dict = {}
    if "connectivity_state" in value:
        import capo_eventbridgev2.types.connectivity_state

        out["ConnectivityState"] = (
            capo_eventbridgev2.types.connectivity_state.serialize_cbor(
                value["connectivity_state"]
            )
        )
    if "state_reason" in value:
        out["StateReason"] = value["state_reason"]
    if "vpc_connection_arn" in value:
        out["VpcConnectionArn"] = value["vpc_connection_arn"]
    return out


def deserialize_cbor(data: dict) -> MskDetails:
    out: MskDetails = {}  # type: ignore[typeddict-item]
    if data.get("ConnectivityState") is not None:
        import capo_eventbridgev2.types.connectivity_state

        out["connectivity_state"] = (
            capo_eventbridgev2.types.connectivity_state.deserialize_cbor(
                data["ConnectivityState"]
            )
        )
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    if data.get("VpcConnectionArn") is not None:
        out["vpc_connection_arn"] = data["VpcConnectionArn"]
    return out
