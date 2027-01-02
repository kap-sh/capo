"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#HorizontalLayoutConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.horizontal_tile_position
    import capo_chime_sdk_media_pipelines.types.tile_aspect_ratio
    import capo_chime_sdk_media_pipelines.types.tile_count
    import capo_chime_sdk_media_pipelines.types.tile_order


class HorizontalLayoutConfiguration(TypedDict, closed=True):
    tile_order: NotRequired["capo_chime_sdk_media_pipelines.types.tile_order.TileOrder"]
    """<p>Sets the automatic ordering of the video tiles.</p>"""
    tile_position: NotRequired[
        "capo_chime_sdk_media_pipelines.types.horizontal_tile_position.HorizontalTilePosition"
    ]
    """<p>Sets the position of horizontal tiles.</p>"""
    tile_count: NotRequired["capo_chime_sdk_media_pipelines.types.tile_count.TileCount"]
    """<p>The maximum number of video tiles to display.</p>"""
    tile_aspect_ratio: NotRequired[
        "capo_chime_sdk_media_pipelines.types.tile_aspect_ratio.TileAspectRatio"
    ]
    """<p>Specifies the aspect ratio of all video tiles.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HorizontalLayoutConfiguration) -> dict:
    out: dict = {}
    if "tile_order" in value:
        import capo_chime_sdk_media_pipelines.types.tile_order

        out["TileOrder"] = (
            capo_chime_sdk_media_pipelines.types.tile_order._serialize_json(
                value["tile_order"]
            )
        )
    if "tile_position" in value:
        import capo_chime_sdk_media_pipelines.types.horizontal_tile_position

        out["TilePosition"] = (
            capo_chime_sdk_media_pipelines.types.horizontal_tile_position._serialize_json(
                value["tile_position"]
            )
        )
    if "tile_count" in value:
        out["TileCount"] = value["tile_count"]
    if "tile_aspect_ratio" in value:
        out["TileAspectRatio"] = value["tile_aspect_ratio"]
    return out


def _deserialize_json(data: dict) -> HorizontalLayoutConfiguration:
    out: HorizontalLayoutConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("TileOrder") is not None:
        import capo_chime_sdk_media_pipelines.types.tile_order

        out["tile_order"] = (
            capo_chime_sdk_media_pipelines.types.tile_order._deserialize_json(
                data["TileOrder"]
            )
        )
    if data.get("TilePosition") is not None:
        import capo_chime_sdk_media_pipelines.types.horizontal_tile_position

        out["tile_position"] = (
            capo_chime_sdk_media_pipelines.types.horizontal_tile_position._deserialize_json(
                data["TilePosition"]
            )
        )
    if data.get("TileCount") is not None:
        out["tile_count"] = data["TileCount"]
    if data.get("TileAspectRatio") is not None:
        out["tile_aspect_ratio"] = data["TileAspectRatio"]
    return out
