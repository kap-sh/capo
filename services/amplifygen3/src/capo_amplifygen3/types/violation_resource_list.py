"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ViolationResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.violation_resource

ViolationResourceList: TypeAlias = list[
    "capo_amplifygen3.types.violation_resource.ViolationResource"
]


# --- restJson1 ser/de ---
def serialize_json(value: ViolationResourceList) -> list:
    import capo_amplifygen3.types.violation_resource

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.violation_resource.serialize_json(item))
    return out


def deserialize_json(data: list) -> ViolationResourceList:
    import capo_amplifygen3.types.violation_resource

    out: ViolationResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.violation_resource.deserialize_json(item))
    return out
