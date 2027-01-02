"""Generated from Smithy shape ``com.amazonaws.rtbfabric#FlowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.flow

FlowList: TypeAlias = list["capo_rtbfabric.types.flow.Flow"]


# --- restJson1 ser/de ---
def _serialize_json(value: FlowList) -> list:
    import capo_rtbfabric.types.flow

    out: list = []
    for item in value:
        out.append(capo_rtbfabric.types.flow._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FlowList:
    import capo_rtbfabric.types.flow

    out: FlowList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rtbfabric.types.flow._deserialize_json(item))
    return out
