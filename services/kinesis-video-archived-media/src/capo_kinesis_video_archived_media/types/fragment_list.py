"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#FragmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_video_archived_media.types.fragment

FragmentList: TypeAlias = list[
    "capo_kinesis_video_archived_media.types.fragment.Fragment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FragmentList:
    import capo_kinesis_video_archived_media.types.fragment

    out: FragmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_video_archived_media.types.fragment._deserialize_json(item)
        )
    return out
