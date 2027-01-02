"""Generated from Smithy shape ``com.amazonaws.mediatailor#GetChannelPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string


class GetChannelPolicyRequest(TypedDict, closed=True):
    channel_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the channel associated with this Channel Policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetChannelPolicyRequest) -> dict:
    out: dict = {}
    return out
