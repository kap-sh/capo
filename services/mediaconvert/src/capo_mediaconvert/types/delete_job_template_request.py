"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DeleteJobTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__string


class DeleteJobTemplateRequest(TypedDict, closed=True):
    name: "capo_mediaconvert.types.__string.__string"
    """The name of the job template to be deleted."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteJobTemplateRequest) -> dict:
    out: dict = {}
    return out
