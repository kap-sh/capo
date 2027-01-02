"""Generated from Smithy shape ``com.amazonaws.quicksight#DataStoriesConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.boolean


class DataStoriesConfigurations(TypedDict, closed=True):
    enabled: "capo_quicksight.types.boolean.Boolean"
    """<p>The data story settings of an embedded Quick Sight console.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataStoriesConfigurations) -> dict:
    out: dict = {}
    out["Enabled"] = value.get("enabled", False)
    return out
