"""Generated from Smithy shape ``com.amazonaws.iotsitewise#GetAssetPropertyValueResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_property_value


class GetAssetPropertyValueResponse(TypedDict, closed=True):
    property_value: NotRequired[
        "capo_iotsitewise.types.asset_property_value.AssetPropertyValue"
    ]
    """<p>The current asset property value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAssetPropertyValueResponse:
    out: GetAssetPropertyValueResponse = {}  # type: ignore[typeddict-item]
    if data.get("propertyValue") is not None:
        import capo_iotsitewise.types.asset_property_value

        out["property_value"] = (
            capo_iotsitewise.types.asset_property_value._deserialize_json(
                data["propertyValue"]
            )
        )
    return out
