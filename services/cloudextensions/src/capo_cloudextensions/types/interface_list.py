"""Generated from Smithy shape ``com.amazonaws.cloudextensions#InterfaceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.interface

InterfaceList: TypeAlias = list["capo_cloudextensions.types.interface.Interface"]


# --- restJson1 ser/de ---
def serialize_json(value: InterfaceList) -> list:
    import capo_cloudextensions.types.interface

    out: list = []
    for item in value:
        out.append(capo_cloudextensions.types.interface.serialize_json(item))
    return out


def deserialize_json(data: list) -> InterfaceList:
    import capo_cloudextensions.types.interface

    out: InterfaceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudextensions.types.interface.deserialize_json(item))
    return out
