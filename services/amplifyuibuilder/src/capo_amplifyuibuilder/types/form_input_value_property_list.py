"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#FormInputValuePropertyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.form_input_value_property

FormInputValuePropertyList: TypeAlias = list[
    "capo_amplifyuibuilder.types.form_input_value_property.FormInputValueProperty"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FormInputValuePropertyList) -> list:
    import capo_amplifyuibuilder.types.form_input_value_property

    out: list = []
    for item in value:
        out.append(
            capo_amplifyuibuilder.types.form_input_value_property._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> FormInputValuePropertyList:
    import capo_amplifyuibuilder.types.form_input_value_property

    out: FormInputValuePropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifyuibuilder.types.form_input_value_property._deserialize_json(
                item
            )
        )
    return out
