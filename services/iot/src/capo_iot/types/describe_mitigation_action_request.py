"""Generated from Smithy shape ``com.amazonaws.iot#DescribeMitigationActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.mitigation_action_name


class DescribeMitigationActionRequest(TypedDict, closed=True):
    action_name: "capo_iot.types.mitigation_action_name.MitigationActionName"
    """<p>The friendly name that uniquely identifies the mitigation action.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeMitigationActionRequest) -> dict:
    out: dict = {}
    return out
