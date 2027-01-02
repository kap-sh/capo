"""Generated from Smithy shape ``com.amazonaws.quicksight#StatePersistenceConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.boolean


class StatePersistenceConfigurations(TypedDict, closed=True):
    enabled: "capo_quicksight.types.boolean.Boolean"
    """<p>Determines if a Quick Sight dashboard's state persistence settings are turned on or off.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StatePersistenceConfigurations) -> dict:
    out: dict = {}
    out["Enabled"] = value.get("enabled", False)
    return out
