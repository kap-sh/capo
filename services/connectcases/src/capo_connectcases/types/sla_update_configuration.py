"""Generated from Smithy shape ``com.amazonaws.connectcases#SlaUpdateConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.target_sla_minutes


class SlaUpdateConfiguration(TypedDict, closed=True):
    target_sla_minutes: "capo_connectcases.types.target_sla_minutes.TargetSlaMinutes"
    """<p>New target duration in minutes within which an SLA should be completed. The new deadline is counted from when the SLA was created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SlaUpdateConfiguration) -> dict:
    out: dict = {}
    out["targetSlaMinutes"] = value["target_sla_minutes"]
    return out


def deserialize_json(data: dict) -> SlaUpdateConfiguration:
    out: SlaUpdateConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("targetSlaMinutes") is not None:
        out["target_sla_minutes"] = data["targetSlaMinutes"]
    else:
        out["target_sla_minutes"] = 0
    return out
