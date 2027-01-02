"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#Images``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_video_archived_media.types.image

Images: TypeAlias = list["capo_kinesis_video_archived_media.types.image.Image"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Images:
    import capo_kinesis_video_archived_media.types.image

    out: Images = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_video_archived_media.types.image._deserialize_json(item)
        )
    return out
