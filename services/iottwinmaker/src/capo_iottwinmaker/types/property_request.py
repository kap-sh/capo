"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#PropertyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.data_value
    import capo_iottwinmaker.types.property_definition_request
    import capo_iottwinmaker.types.property_update_type


class PropertyRequest(TypedDict, closed=True):
    definition: NotRequired[
        "capo_iottwinmaker.types.property_definition_request.PropertyDefinitionRequest"
    ]
    """<p>An object that specifies information about a property.</p>"""
    value: NotRequired["capo_iottwinmaker.types.data_value.DataValue"]
    """<p>The value of the property.</p>"""
    update_type: NotRequired[
        "capo_iottwinmaker.types.property_update_type.PropertyUpdateType"
    ]
    """<p>The update type of the update property request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PropertyRequest) -> dict:
    out: dict = {}
    if "definition" in value:
        import capo_iottwinmaker.types.property_definition_request

        out["definition"] = (
            capo_iottwinmaker.types.property_definition_request._serialize_json(
                value["definition"]
            )
        )
    if "value" in value:
        import capo_iottwinmaker.types.data_value

        out["value"] = capo_iottwinmaker.types.data_value._serialize_json(
            value["value"]
        )
    if "update_type" in value:
        out["updateType"] = value["update_type"]
    return out
