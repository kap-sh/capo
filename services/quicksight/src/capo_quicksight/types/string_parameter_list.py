"""Generated from Smithy shape ``com.amazonaws.quicksight#StringParameterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.string_parameter

StringParameterList: TypeAlias = list[
    "capo_quicksight.types.string_parameter.StringParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StringParameterList) -> list:
    import capo_quicksight.types.string_parameter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.string_parameter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> StringParameterList:
    import capo_quicksight.types.string_parameter

    out: StringParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.string_parameter._deserialize_json(item))
    return out


def _redact_sensitive(value: StringParameterList) -> list[Any]:
    import capo_quicksight.types.string_parameter

    return [
        capo_quicksight.types.string_parameter._redact_sensitive(item) for item in value
    ]
