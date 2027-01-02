"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#GetPropertyValueResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.next_token
    import capo_iottwinmaker.types.property_latest_value_map
    import capo_iottwinmaker.types.tabular_property_values


class GetPropertyValueResponse(TypedDict, closed=True):
    property_values: NotRequired[
        "capo_iottwinmaker.types.property_latest_value_map.PropertyLatestValueMap"
    ]
    """<p>An object that maps strings to the properties and latest property values in the response. Each string in the mapping must be unique to this object.</p>"""
    next_token: NotRequired["capo_iottwinmaker.types.next_token.NextToken"]
    """<p>The string that specifies the next page of results.</p>"""
    tabular_property_values: NotRequired[
        "capo_iottwinmaker.types.tabular_property_values.TabularPropertyValues"
    ]
    """<p>A table of property values.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPropertyValueResponse:
    out: GetPropertyValueResponse = {}  # type: ignore[typeddict-item]
    if data.get("propertyValues") is not None:
        import capo_iottwinmaker.types.property_latest_value_map

        out["property_values"] = (
            capo_iottwinmaker.types.property_latest_value_map._deserialize_json(
                data["propertyValues"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("tabularPropertyValues") is not None:
        import capo_iottwinmaker.types.tabular_property_values

        out["tabular_property_values"] = (
            capo_iottwinmaker.types.tabular_property_values._deserialize_json(
                data["tabularPropertyValues"]
            )
        )
    return out
