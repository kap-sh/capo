"""Generated from Smithy shape ``com.amazonaws.quicksight#SchedulesConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.boolean


class SchedulesConfigurations(TypedDict, closed=True):
    enabled: "capo_quicksight.types.boolean.Boolean"
    """<p>The schedules configuration for an embedded Quick Sight dashboard.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SchedulesConfigurations) -> dict:
    out: dict = {}
    out["Enabled"] = value.get("enabled", False)
    return out
