"""Generated from Smithy shape ``com.amazonaws.mediatailor#DeleteChannelPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string


class DeleteChannelPolicyRequest(TypedDict, closed=True):
    channel_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the channel associated with this channel policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteChannelPolicyRequest) -> dict:
    out: dict = {}
    return out
