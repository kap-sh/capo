"""Generated from Smithy shape ``com.amazonaws.codecatalyst#GetSpaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.name_string


class GetSpaceRequest(TypedDict, closed=True):
    name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the space.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSpaceRequest) -> dict:
    out: dict = {}
    return out
