"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#PropertyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.boolean
    import capo_iottwinmaker.types.data_value
    import capo_iottwinmaker.types.property_definition_response


class PropertyResponse(TypedDict, closed=True):
    definition: NotRequired[
        "capo_iottwinmaker.types.property_definition_response.PropertyDefinitionResponse"
    ]
    """<p>An object that specifies information about a property.</p>"""
    value: NotRequired["capo_iottwinmaker.types.data_value.DataValue"]
    """<p>The value of the property.</p>"""
    are_all_property_values_returned: NotRequired[
        "capo_iottwinmaker.types.boolean.Boolean"
    ]
    """<p>This flag notes whether all values of a list or map type property are returned in the API response. The maximum number of values per property returned is 50.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PropertyResponse:
    out: PropertyResponse = {}  # type: ignore[typeddict-item]
    if data.get("definition") is not None:
        import capo_iottwinmaker.types.property_definition_response

        out["definition"] = (
            capo_iottwinmaker.types.property_definition_response._deserialize_json(
                data["definition"]
            )
        )
    if data.get("value") is not None:
        import capo_iottwinmaker.types.data_value

        out["value"] = capo_iottwinmaker.types.data_value._deserialize_json(
            data["value"]
        )
    if data.get("areAllPropertyValuesReturned") is not None:
        out["are_all_property_values_returned"] = data["areAllPropertyValuesReturned"]
    return out
