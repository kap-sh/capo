"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#PropertyLatestValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iottwinmaker.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iottwinmaker.types.data_value
    import capo_iottwinmaker.types.entity_property_reference


class PropertyLatestValue(TypedDict, closed=True):
    property_reference: (
        "capo_iottwinmaker.types.entity_property_reference.EntityPropertyReference"
    )
    """<p>An object that specifies information about a property.</p>"""
    property_value: NotRequired["capo_iottwinmaker.types.data_value.DataValue"]
    """<p>The value of the property.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PropertyLatestValue:
    out: PropertyLatestValue = {}  # type: ignore[typeddict-item]
    if data.get("propertyReference") is not None:
        import capo_iottwinmaker.types.entity_property_reference

        out["property_reference"] = (
            capo_iottwinmaker.types.entity_property_reference._deserialize_json(
                data["propertyReference"]
            )
        )
    else:
        raise DeserializationError("PropertyLatestValue.property_reference required")
    if data.get("propertyValue") is not None:
        import capo_iottwinmaker.types.data_value

        out["property_value"] = capo_iottwinmaker.types.data_value._deserialize_json(
            data["propertyValue"]
        )
    return out
