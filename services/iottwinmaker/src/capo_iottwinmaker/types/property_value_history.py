"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#PropertyValueHistory``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iottwinmaker.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iottwinmaker.types.entity_property_reference
    import capo_iottwinmaker.types.values


class PropertyValueHistory(TypedDict, closed=True):
    entity_property_reference: (
        "capo_iottwinmaker.types.entity_property_reference.EntityPropertyReference"
    )
    """<p>An object that uniquely identifies an entity property.</p>"""
    values: NotRequired["capo_iottwinmaker.types.values.Values"]
    """<p>A list of objects that contain information about the values in the history of a time series property.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PropertyValueHistory:
    out: PropertyValueHistory = {}  # type: ignore[typeddict-item]
    if data.get("entityPropertyReference") is not None:
        import capo_iottwinmaker.types.entity_property_reference

        out["entity_property_reference"] = (
            capo_iottwinmaker.types.entity_property_reference._deserialize_json(
                data["entityPropertyReference"]
            )
        )
    else:
        raise DeserializationError(
            "PropertyValueHistory.entity_property_reference required"
        )
    if data.get("values") is not None:
        import capo_iottwinmaker.types.values

        out["values"] = capo_iottwinmaker.types.values._deserialize_json(data["values"])
    return out
