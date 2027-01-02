"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#FormInputValueProperty``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.form_input_value_property_binding_properties
    import capo_amplifyuibuilder.types.form_input_value_property_list


class FormInputValueProperty(TypedDict, closed=True):
    value: NotRequired["str"]
    """<p>The value to assign to the input field.</p>"""
    binding_properties: NotRequired[
        "capo_amplifyuibuilder.types.form_input_value_property_binding_properties.FormInputValuePropertyBindingProperties"
    ]
    """<p>The information to bind fields to data at runtime.</p>"""
    concat: NotRequired[
        "capo_amplifyuibuilder.types.form_input_value_property_list.FormInputValuePropertyList"
    ]
    """<p>A list of form properties to concatenate to create the value to assign to this field property.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FormInputValueProperty) -> dict:
    out: dict = {}
    if "value" in value:
        out["value"] = value["value"]
    if "binding_properties" in value:
        import capo_amplifyuibuilder.types.form_input_value_property_binding_properties

        out["bindingProperties"] = (
            capo_amplifyuibuilder.types.form_input_value_property_binding_properties._serialize_json(
                value["binding_properties"]
            )
        )
    if "concat" in value:
        import capo_amplifyuibuilder.types.form_input_value_property_list

        out["concat"] = (
            capo_amplifyuibuilder.types.form_input_value_property_list._serialize_json(
                value["concat"]
            )
        )
    return out


def _deserialize_json(data: dict) -> FormInputValueProperty:
    out: FormInputValueProperty = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("bindingProperties") is not None:
        import capo_amplifyuibuilder.types.form_input_value_property_binding_properties

        out["binding_properties"] = (
            capo_amplifyuibuilder.types.form_input_value_property_binding_properties._deserialize_json(
                data["bindingProperties"]
            )
        )
    if data.get("concat") is not None:
        import capo_amplifyuibuilder.types.form_input_value_property_list

        out["concat"] = (
            capo_amplifyuibuilder.types.form_input_value_property_list._deserialize_json(
                data["concat"]
            )
        )
    return out
