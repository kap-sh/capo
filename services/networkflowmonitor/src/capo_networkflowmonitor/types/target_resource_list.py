"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#TargetResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.target_resource

TargetResourceList: TypeAlias = list[
    "capo_networkflowmonitor.types.target_resource.TargetResource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TargetResourceList) -> list:
    import capo_networkflowmonitor.types.target_resource

    out: list = []
    for item in value:
        out.append(capo_networkflowmonitor.types.target_resource._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TargetResourceList:
    import capo_networkflowmonitor.types.target_resource

    out: TargetResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkflowmonitor.types.target_resource._deserialize_json(item)
        )
    return out
