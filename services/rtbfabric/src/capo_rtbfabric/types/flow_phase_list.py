"""Generated from Smithy shape ``com.amazonaws.rtbfabric#FlowPhaseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.flow_phase

FlowPhaseList: TypeAlias = list["capo_rtbfabric.types.flow_phase.FlowPhase"]


# --- restJson1 ser/de ---
def serialize_json(value: FlowPhaseList) -> list:
    import capo_rtbfabric.types.flow_phase

    out: list = []
    for item in value:
        out.append(capo_rtbfabric.types.flow_phase.serialize_json(item))
    return out


def deserialize_json(data: list) -> FlowPhaseList:
    import capo_rtbfabric.types.flow_phase

    out: FlowPhaseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rtbfabric.types.flow_phase.deserialize_json(item))
    return out
