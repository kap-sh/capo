"""Generated from Smithy shape ``com.amazonaws.oam#GetSinkPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_oam.types.resource_identifier


class GetSinkPolicyInput(TypedDict, closed=True):
    sink_identifier: "capo_oam.types.resource_identifier.ResourceIdentifier"
    """<p>The ARN of the sink to retrieve the policy of.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSinkPolicyInput) -> dict:
    out: dict = {}
    out["SinkIdentifier"] = value["sink_identifier"]
    return out
