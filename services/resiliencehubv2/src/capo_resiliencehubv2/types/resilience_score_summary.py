"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ResilienceScoreSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.score_band


class ResilienceScoreSummary(TypedDict, closed=True):
    score: NotRequired["float"]
    """<p>The resilience score of the service, from 0 to 100.</p>"""
    band: NotRequired["capo_resiliencehubv2.types.score_band.ScoreBand"]
    """<p>The band that the resilience score falls into.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ResilienceScoreSummary) -> dict:
    out: dict = {}
    if "score" in value:
        out["score"] = (
            "NaN"
            if value["score"] != value["score"]
            else "Infinity"
            if value["score"] == float("inf")
            else "-Infinity"
            if value["score"] == float("-inf")
            else value["score"]
        )
    if "band" in value:
        import capo_resiliencehubv2.types.score_band

        out["band"] = capo_resiliencehubv2.types.score_band.serialize_json(
            value["band"]
        )
    return out


def deserialize_json(data: dict) -> ResilienceScoreSummary:
    out: ResilienceScoreSummary = {}  # type: ignore[typeddict-item]
    if data.get("score") is not None:
        out["score"] = float(data["score"])
    if data.get("band") is not None:
        import capo_resiliencehubv2.types.score_band

        out["band"] = capo_resiliencehubv2.types.score_band.deserialize_json(
            data["band"]
        )
    return out
