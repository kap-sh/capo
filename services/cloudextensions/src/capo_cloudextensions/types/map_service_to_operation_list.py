"""Generated from Smithy shape ``com.amazonaws.cloudextensions#MapServiceToOperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.operation_list
    import capo_cloudextensions.types.string_1_32

MapServiceToOperationList: TypeAlias = dict[
    "capo_cloudextensions.types.string_1_32.String_1_32",
    "capo_cloudextensions.types.operation_list.OperationList",
]


# --- restJson1 ser/de ---
def serialize_json(input_to_serialize: MapServiceToOperationList) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_cloudextensions.types.operation_list

        out[key] = capo_cloudextensions.types.operation_list.serialize_json(value)
    return out


def deserialize_json(data: dict) -> MapServiceToOperationList:
    out: MapServiceToOperationList = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_cloudextensions.types.operation_list

        out[key] = capo_cloudextensions.types.operation_list.deserialize_json(value)
    return out
