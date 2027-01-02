"""Generated from Smithy shape ``com.amazonaws.groundstation#GetConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.config_capability_type
    import capo_groundstation.types.uuid


class GetConfigRequest(TypedDict, closed=True):
    config_id: "capo_groundstation.types.uuid.Uuid"
    """<p>UUID of a <code>Config</code>.</p>"""
    config_type: "capo_groundstation.types.config_capability_type.ConfigCapabilityType"
    """<p>Type of a <code>Config</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetConfigRequest) -> dict:
    out: dict = {}
    return out
