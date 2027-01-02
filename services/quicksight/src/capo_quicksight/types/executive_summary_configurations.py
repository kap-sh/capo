"""Generated from Smithy shape ``com.amazonaws.quicksight#ExecutiveSummaryConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.boolean


class ExecutiveSummaryConfigurations(TypedDict, closed=True):
    enabled: "capo_quicksight.types.boolean.Boolean"
    """<p>The executive summary settings of an embedded Quick Sight console or dashboard.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExecutiveSummaryConfigurations) -> dict:
    out: dict = {}
    out["Enabled"] = value.get("enabled", False)
    return out
