"""Generated from Smithy shape ``com.amazonaws.athena#LogTypesMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.log_type_key
    import capo_athena.types.log_type_values_list

LogTypesMap: TypeAlias = dict[
    "capo_athena.types.log_type_key.LogTypeKey",
    "capo_athena.types.log_type_values_list.LogTypeValuesList",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: LogTypesMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_athena.types.log_type_values_list

        out[key] = capo_athena.types.log_type_values_list._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> LogTypesMap:
    out: LogTypesMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_athena.types.log_type_values_list

        out[key] = capo_athena.types.log_type_values_list._deserialize_json(value)
    return out
