"""Generated from Smithy shape ``com.amazonaws.inspector2#EpssDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.epss_score_value


class EpssDetails(TypedDict, closed=True):
    score: "capo_inspector2.types.epss_score_value.EpssScoreValue"
    """<p>The EPSS score.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EpssDetails:
    out: EpssDetails = {}  # type: ignore[typeddict-item]
    if data.get("score") is not None:
        out["score"] = float(data["score"])
    else:
        out["score"] = 0
    return out
