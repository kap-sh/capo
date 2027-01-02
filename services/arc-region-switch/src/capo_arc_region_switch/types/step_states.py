"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#StepStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.step_state

StepStates: TypeAlias = list["capo_arc_region_switch.types.step_state.StepState"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> StepStates:
    import capo_arc_region_switch.types.step_state

    out: StepStates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.step_state._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> StepStates:
    import capo_arc_region_switch.types.step_state

    out: StepStates = []
    for item in data:
        if item is None:
            continue
        out.append(capo_arc_region_switch.types.step_state._deserialize_cbor(item))
    return out
