"""Generated from Smithy shape ``com.amazonaws.medialive#ThumbnailDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_thumbnail
    import capo_medialive.types.__string


class ThumbnailDetail(TypedDict, closed=True):
    pipeline_id: NotRequired["capo_medialive.types.__string.__string"]
    """Pipeline ID"""
    thumbnails: NotRequired[
        "capo_medialive.types.__list_of_thumbnail.__listOfThumbnail"
    ]
    """thumbnails of a single pipeline"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThumbnailDetail:
    out: ThumbnailDetail = {}  # type: ignore[typeddict-item]
    if data.get("pipelineId") is not None:
        out["pipeline_id"] = data["pipelineId"]
    if data.get("thumbnails") is not None:
        import capo_medialive.types.__list_of_thumbnail

        out["thumbnails"] = capo_medialive.types.__list_of_thumbnail._deserialize_json(
            data["thumbnails"]
        )
    return out
