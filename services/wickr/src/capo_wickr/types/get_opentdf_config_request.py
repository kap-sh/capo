"""Generated from Smithy shape ``com.amazonaws.wickr#GetOpentdfConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.network_id


class GetOpentdfConfigRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network for which OpenTDF integration will be retrieved.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetOpentdfConfigRequest) -> dict:
    out: dict = {}
    return out
