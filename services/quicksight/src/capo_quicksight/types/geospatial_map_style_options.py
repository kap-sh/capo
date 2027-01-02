"""Generated from Smithy shape ``com.amazonaws.quicksight#GeospatialMapStyleOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.base_map_style_type


class GeospatialMapStyleOptions(TypedDict, closed=True):
    base_map_style: NotRequired[
        "capo_quicksight.types.base_map_style_type.BaseMapStyleType"
    ]
    """<p>The base map style of the geospatial map.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GeospatialMapStyleOptions) -> dict:
    out: dict = {}
    if "base_map_style" in value:
        import capo_quicksight.types.base_map_style_type

        out["BaseMapStyle"] = capo_quicksight.types.base_map_style_type._serialize_json(
            value["base_map_style"]
        )
    return out


def _deserialize_json(data: dict) -> GeospatialMapStyleOptions:
    out: GeospatialMapStyleOptions = {}  # type: ignore[typeddict-item]
    if data.get("BaseMapStyle") is not None:
        import capo_quicksight.types.base_map_style_type

        out["base_map_style"] = (
            capo_quicksight.types.base_map_style_type._deserialize_json(
                data["BaseMapStyle"]
            )
        )
    return out
