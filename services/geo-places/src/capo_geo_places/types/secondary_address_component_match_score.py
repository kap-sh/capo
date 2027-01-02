"""Generated from Smithy shape ``com.amazonaws.geoplaces#SecondaryAddressComponentMatchScore``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_geo_places.types.match_score


class SecondaryAddressComponentMatchScore(TypedDict, closed=True):
    number: "capo_geo_places.types.match_score.MatchScore"
    """<p>Match score for the secondary address number.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SecondaryAddressComponentMatchScore:
    out: SecondaryAddressComponentMatchScore = {}  # type: ignore[typeddict-item]
    if data.get("Number") is not None:
        out["number"] = float(data["Number"])
    else:
        out["number"] = 0
    return out
