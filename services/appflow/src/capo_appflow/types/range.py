"""Generated from Smithy shape ``com.amazonaws.appflow#Range``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.double


class Range(TypedDict, closed=True):
    maximum: "capo_appflow.types.double.Double"
    """<p>Maximum value supported by the field.</p>"""
    minimum: "capo_appflow.types.double.Double"
    """<p>Minimum value supported by the field.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Range:
    out: Range = {}  # type: ignore[typeddict-item]
    if data.get("maximum") is not None:
        out["maximum"] = float(data["maximum"])
    else:
        out["maximum"] = 0
    if data.get("minimum") is not None:
        out["minimum"] = float(data["minimum"])
    else:
        out["minimum"] = 0
    return out
