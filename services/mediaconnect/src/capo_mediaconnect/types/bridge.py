"""Generated from Smithy shape ``com.amazonaws.mediaconnect#Bridge``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_bridge_output
    import capo_mediaconnect.types.__list_of_bridge_source
    import capo_mediaconnect.types.__list_of_message_detail
    import capo_mediaconnect.types.bridge_state
    import capo_mediaconnect.types.egress_gateway_bridge
    import capo_mediaconnect.types.failover_config
    import capo_mediaconnect.types.ingress_gateway_bridge


class Bridge(TypedDict, closed=True):
    bridge_arn: NotRequired["str"]
    """<p> The Amazon Resource Number (ARN) of the bridge.</p>"""
    bridge_messages: NotRequired[
        "capo_mediaconnect.types.__list_of_message_detail.__listOfMessageDetail"
    ]
    """<p> Messages with details about the bridge. </p>"""
    bridge_state: NotRequired["capo_mediaconnect.types.bridge_state.BridgeState"]
    """<p>The state of the bridge. </p>"""
    egress_gateway_bridge: NotRequired[
        "capo_mediaconnect.types.egress_gateway_bridge.EgressGatewayBridge"
    ]
    """<p> An egress bridge is a cloud-to-ground bridge. The content comes from an existing MediaConnect flow and is delivered to your premises. </p>"""
    ingress_gateway_bridge: NotRequired[
        "capo_mediaconnect.types.ingress_gateway_bridge.IngressGatewayBridge"
    ]
    """<p> An ingress bridge is a ground-to-cloud bridge. The content originates at your premises and is delivered to the cloud. </p>"""
    name: NotRequired["str"]
    """<p> The name of the bridge.</p>"""
    outputs: NotRequired[
        "capo_mediaconnect.types.__list_of_bridge_output.__listOfBridgeOutput"
    ]
    """<p> The outputs on this bridge.</p>"""
    placement_arn: NotRequired["str"]
    """<p> The placement Amazon Resource Number (ARN) of the bridge.</p>"""
    source_failover_config: NotRequired[
        "capo_mediaconnect.types.failover_config.FailoverConfig"
    ]
    """<p> The settings for source failover. </p>"""
    sources: NotRequired[
        "capo_mediaconnect.types.__list_of_bridge_source.__listOfBridgeSource"
    ]
    """<p> The sources on this bridge.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Bridge:
    out: Bridge = {}  # type: ignore[typeddict-item]
    if data.get("bridgeArn") is not None:
        out["bridge_arn"] = data["bridgeArn"]
    if data.get("bridgeMessages") is not None:
        import capo_mediaconnect.types.__list_of_message_detail

        out["bridge_messages"] = (
            capo_mediaconnect.types.__list_of_message_detail._deserialize_json(
                data["bridgeMessages"]
            )
        )
    if data.get("bridgeState") is not None:
        import capo_mediaconnect.types.bridge_state

        out["bridge_state"] = capo_mediaconnect.types.bridge_state._deserialize_json(
            data["bridgeState"]
        )
    if data.get("egressGatewayBridge") is not None:
        import capo_mediaconnect.types.egress_gateway_bridge

        out["egress_gateway_bridge"] = (
            capo_mediaconnect.types.egress_gateway_bridge._deserialize_json(
                data["egressGatewayBridge"]
            )
        )
    if data.get("ingressGatewayBridge") is not None:
        import capo_mediaconnect.types.ingress_gateway_bridge

        out["ingress_gateway_bridge"] = (
            capo_mediaconnect.types.ingress_gateway_bridge._deserialize_json(
                data["ingressGatewayBridge"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("outputs") is not None:
        import capo_mediaconnect.types.__list_of_bridge_output

        out["outputs"] = (
            capo_mediaconnect.types.__list_of_bridge_output._deserialize_json(
                data["outputs"]
            )
        )
    if data.get("placementArn") is not None:
        out["placement_arn"] = data["placementArn"]
    if data.get("sourceFailoverConfig") is not None:
        import capo_mediaconnect.types.failover_config

        out["source_failover_config"] = (
            capo_mediaconnect.types.failover_config._deserialize_json(
                data["sourceFailoverConfig"]
            )
        )
    if data.get("sources") is not None:
        import capo_mediaconnect.types.__list_of_bridge_source

        out["sources"] = (
            capo_mediaconnect.types.__list_of_bridge_source._deserialize_json(
                data["sources"]
            )
        )
    return out
