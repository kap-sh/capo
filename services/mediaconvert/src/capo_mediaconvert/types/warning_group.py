"""Generated from Smithy shape ``com.amazonaws.mediaconvert#WarningGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer


class WarningGroup(TypedDict, closed=True):
    code: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """Warning code that identifies a specific warning in the job. For more information, see https://docs.aws.amazon.com/mediaconvert/latest/ug/warning_codes.html"""
    count: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """The number of times this warning occurred in the job."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WarningGroup:
    out: WarningGroup = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("count") is not None:
        out["count"] = data["count"]
    return out
