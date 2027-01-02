"""Generated from Smithy shape ``com.amazonaws.quicksight#IntegerParameterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.integer_parameter

IntegerParameterList: TypeAlias = list[
    "capo_quicksight.types.integer_parameter.IntegerParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntegerParameterList) -> list:
    import capo_quicksight.types.integer_parameter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.integer_parameter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> IntegerParameterList:
    import capo_quicksight.types.integer_parameter

    out: IntegerParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.integer_parameter._deserialize_json(item))
    return out


def _redact_sensitive(value: IntegerParameterList) -> list[Any]:
    import capo_quicksight.types.integer_parameter

    return [
        capo_quicksight.types.integer_parameter._redact_sensitive(item)
        for item in value
    ]
