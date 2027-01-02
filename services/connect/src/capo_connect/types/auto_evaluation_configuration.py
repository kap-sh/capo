"""Generated from Smithy shape ``com.amazonaws.connect#AutoEvaluationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.boolean


class AutoEvaluationConfiguration(TypedDict, closed=True):
    enabled: "capo_connect.types.boolean.Boolean"
    """<p>Whether automated evaluations are enabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AutoEvaluationConfiguration) -> dict:
    out: dict = {}
    out["Enabled"] = value.get("enabled", False)
    return out
