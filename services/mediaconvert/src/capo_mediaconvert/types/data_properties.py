"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DataProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__string


class DataProperties(TypedDict, closed=True):
    language_code: NotRequired["capo_mediaconvert.types.__string.__string"]
    """The language code of the data track, in three character ISO 639-3 format."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataProperties:
    out: DataProperties = {}  # type: ignore[typeddict-item]
    if data.get("languageCode") is not None:
        out["language_code"] = data["languageCode"]
    return out
