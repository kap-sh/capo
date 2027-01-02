"""Generated from Smithy shape ``com.amazonaws.mediatailor#GetPlaybackConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string


class GetPlaybackConfigurationRequest(TypedDict, closed=True):
    name: "capo_mediatailor.types.__string.__string"
    """<p>The identifier for the playback configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetPlaybackConfigurationRequest) -> dict:
    out: dict = {}
    return out
