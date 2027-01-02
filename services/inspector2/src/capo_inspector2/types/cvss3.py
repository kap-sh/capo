"""Generated from Smithy shape ``com.amazonaws.inspector2#Cvss3``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cvss_base_score
    import capo_inspector2.types.cvss_scoring_vector


class Cvss3(TypedDict, closed=True):
    base_score: "capo_inspector2.types.cvss_base_score.CvssBaseScore"
    """<p>The CVSS v3 base score for the vulnerability.</p>"""
    scoring_vector: NotRequired[
        "capo_inspector2.types.cvss_scoring_vector.CvssScoringVector"
    ]
    """<p>The scoring vector associated with the CVSS v3 score.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Cvss3:
    out: Cvss3 = {}  # type: ignore[typeddict-item]
    if data.get("baseScore") is not None:
        out["base_score"] = float(data["baseScore"])
    else:
        out["base_score"] = 0
    if data.get("scoringVector") is not None:
        out["scoring_vector"] = data["scoringVector"]
    return out
