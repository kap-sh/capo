"""Generated from Smithy shape ``com.amazonaws.medialive#WebvttSourceSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string_min1


class WebvttSourceSettings(TypedDict, closed=True):
    group_id: NotRequired["capo_medialive.types.__string_min1.__stringMin1"]
    """Optional. The "GROUP-ID" attribute of the #EXT-X-MEDIA subtitle rendition to use from the HLS source. Specify it together with name; the pair must exactly match one rendition, otherwise this caption selector produces no captions. If neither groupId nor name is specified, MediaLive selects the rendition whose LANGUAGE matches the caption selector's language code (case-insensitive), then the DEFAULT=YES rendition, then the first subtitle rendition listed in the master playlist."""
    name: NotRequired["capo_medialive.types.__string_min1.__stringMin1"]
    """Optional. The "NAME" attribute of the #EXT-X-MEDIA subtitle rendition to use from the HLS source. Specify it together with groupId; the pair must exactly match one rendition, otherwise this caption selector produces no captions. If neither groupId nor name is specified, MediaLive selects the rendition whose LANGUAGE matches the caption selector's language code (case-insensitive), then the DEFAULT=YES rendition, then the first subtitle rendition listed in the master playlist."""


# --- restJson1 ser/de ---
def _serialize_json(value: WebvttSourceSettings) -> dict:
    out: dict = {}
    if "group_id" in value:
        out["groupId"] = value["group_id"]
    if "name" in value:
        out["name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> WebvttSourceSettings:
    out: WebvttSourceSettings = {}  # type: ignore[typeddict-item]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
