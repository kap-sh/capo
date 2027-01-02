"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#ArcRoutingControlStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.arc_routing_control_state

ArcRoutingControlStates: TypeAlias = list[
    "capo_arc_region_switch.types.arc_routing_control_state.ArcRoutingControlState"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ArcRoutingControlStates) -> list:
    import capo_arc_region_switch.types.arc_routing_control_state

    out: list = []
    for item in value:
        out.append(
            capo_arc_region_switch.types.arc_routing_control_state._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> ArcRoutingControlStates:
    import capo_arc_region_switch.types.arc_routing_control_state

    out: ArcRoutingControlStates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.arc_routing_control_state._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ArcRoutingControlStates) -> list:
    import capo_arc_region_switch.types.arc_routing_control_state

    out: list = []
    for item in value:
        out.append(
            capo_arc_region_switch.types.arc_routing_control_state._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> ArcRoutingControlStates:
    import capo_arc_region_switch.types.arc_routing_control_state

    out: ArcRoutingControlStates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.arc_routing_control_state._deserialize_cbor(
                item
            )
        )
    return out
