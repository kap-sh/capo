"""Generated from Smithy shape ``com.amazonaws.medialive#HlsId3SegmentTaggingScheduleActionSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class HlsId3SegmentTaggingScheduleActionSettings(TypedDict, closed=True):
    tag: NotRequired["capo_medialive.types.__string.__string"]
    """Complete this parameter if you want to specify only the metadata, not the entire frame. MediaLive will insert the metadata in a TXXX frame. Enter the value as plain text. You can include standard MediaLive variable data such as the current segment number."""
    id3: NotRequired["capo_medialive.types.__string.__string"]
    """Complete this parameter if you want to specify the entire ID3 metadata. Enter a base64 string that contains one or more fully formed ID3 tags, according to the ID3 specification: http://id3.org/id3v2.4.0-structure"""


# --- restJson1 ser/de ---
def _serialize_json(value: HlsId3SegmentTaggingScheduleActionSettings) -> dict:
    out: dict = {}
    if "tag" in value:
        out["tag"] = value["tag"]
    if "id3" in value:
        out["id3"] = value["id3"]
    return out


def _deserialize_json(data: dict) -> HlsId3SegmentTaggingScheduleActionSettings:
    out: HlsId3SegmentTaggingScheduleActionSettings = {}  # type: ignore[typeddict-item]
    if data.get("tag") is not None:
        out["tag"] = data["tag"]
    if data.get("id3") is not None:
        out["id3"] = data["id3"]
    return out
