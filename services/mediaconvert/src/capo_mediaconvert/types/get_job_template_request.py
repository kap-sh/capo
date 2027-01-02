"""Generated from Smithy shape ``com.amazonaws.mediaconvert#GetJobTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__string


class GetJobTemplateRequest(TypedDict, closed=True):
    name: "capo_mediaconvert.types.__string.__string"
    """The name of the job template."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetJobTemplateRequest) -> dict:
    out: dict = {}
    return out
