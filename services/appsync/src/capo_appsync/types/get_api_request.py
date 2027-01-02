"""Generated from Smithy shape ``com.amazonaws.appsync#GetApiRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.string


class GetApiRequest(TypedDict, closed=True):
    api_id: "capo_appsync.types.string.String"
    """<p>The <code>Api</code> ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetApiRequest) -> dict:
    out: dict = {}
    return out
