"""Generated from Smithy shape ``com.amazonaws.inspector2#Epss``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.epss_score


class Epss(TypedDict, closed=True):
    score: "capo_inspector2.types.epss_score.EpssScore"
    """<p>The Exploit Prediction Scoring System (EPSS) score.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Epss:
    out: Epss = {}  # type: ignore[typeddict-item]
    if data.get("score") is not None:
        out["score"] = float(data["score"])
    else:
        out["score"] = 0
    return out
