"""Generated from Smithy shape ``com.amazonaws.appsync#DeleteApiRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.string


class DeleteApiRequest(TypedDict, closed=True):
    api_id: "capo_appsync.types.string.String"
    """<p>The <code>Api</code> ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteApiRequest) -> dict:
    out: dict = {}
    return out
