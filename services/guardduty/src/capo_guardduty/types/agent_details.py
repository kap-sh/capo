"""Generated from Smithy shape ``com.amazonaws.guardduty#AgentDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class AgentDetails(TypedDict, closed=True):
    version: NotRequired["capo_guardduty.types.string.String"]
    """<p>Version of the installed GuardDuty security agent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgentDetails:
    out: AgentDetails = {}  # type: ignore[typeddict-item]
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
