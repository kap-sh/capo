"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ComponentBindingPropertiesValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.component_binding_properties_value_properties


class ComponentBindingPropertiesValue(TypedDict, closed=True):
    type: NotRequired["str"]
    """<p>The property type.</p>"""
    binding_properties: NotRequired[
        "capo_amplifyuibuilder.types.component_binding_properties_value_properties.ComponentBindingPropertiesValueProperties"
    ]
    """<p>Describes the properties to customize with data at runtime.</p>"""
    default_value: NotRequired["str"]
    """<p>The default value of the property.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentBindingPropertiesValue) -> dict:
    out: dict = {}
    if "type" in value:
        out["type"] = value["type"]
    if "binding_properties" in value:
        import capo_amplifyuibuilder.types.component_binding_properties_value_properties

        out["bindingProperties"] = (
            capo_amplifyuibuilder.types.component_binding_properties_value_properties._serialize_json(
                value["binding_properties"]
            )
        )
    if "default_value" in value:
        out["defaultValue"] = value["default_value"]
    return out


def _deserialize_json(data: dict) -> ComponentBindingPropertiesValue:
    out: ComponentBindingPropertiesValue = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("bindingProperties") is not None:
        import capo_amplifyuibuilder.types.component_binding_properties_value_properties

        out["binding_properties"] = (
            capo_amplifyuibuilder.types.component_binding_properties_value_properties._deserialize_json(
                data["bindingProperties"]
            )
        )
    if data.get("defaultValue") is not None:
        out["default_value"] = data["defaultValue"]
    return out
