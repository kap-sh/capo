"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ScoreThresholds``."""

from typing_extensions import NotRequired, TypedDict


class ScoreThresholds(TypedDict, closed=True):
    good: NotRequired["int"]
    """<p>The lowest score, from 0 to 100, in the GOOD band.</p>"""
    fair: NotRequired["int"]
    """<p>The lowest score, from 0 to 100, in the FAIR band.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScoreThresholds) -> dict:
    out: dict = {}
    if "good" in value:
        out["good"] = value["good"]
    if "fair" in value:
        out["fair"] = value["fair"]
    return out


def _deserialize_json(data: dict) -> ScoreThresholds:
    out: ScoreThresholds = {}  # type: ignore[typeddict-item]
    if data.get("good") is not None:
        out["good"] = data["good"]
    if data.get("fair") is not None:
        out["fair"] = data["fair"]
    return out
