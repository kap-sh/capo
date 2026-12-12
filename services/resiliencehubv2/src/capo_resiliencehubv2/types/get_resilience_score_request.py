"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#GetResilienceScoreRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.score_thresholds
    import capo_resiliencehubv2.types.scoring_signals


class GetResilienceScoreRequest(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    """<p>The ARN of the service to retrieve the score for.</p>"""
    signals: NotRequired["capo_resiliencehubv2.types.scoring_signals.ScoringSignals"]
    """<p>The signal settings of a proposed scoring configuration to preview.</p>"""
    score_thresholds: NotRequired[
        "capo_resiliencehubv2.types.score_thresholds.ScoreThresholds"
    ]
    """<p>The score thresholds of a proposed scoring configuration to preview.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetResilienceScoreRequest) -> dict:
    out: dict = {}
    out["serviceArn"] = value["service_arn"]
    if "signals" in value:
        import capo_resiliencehubv2.types.scoring_signals

        out["signals"] = capo_resiliencehubv2.types.scoring_signals.serialize_json(
            value["signals"]
        )
    if "score_thresholds" in value:
        import capo_resiliencehubv2.types.score_thresholds

        out["scoreThresholds"] = (
            capo_resiliencehubv2.types.score_thresholds.serialize_json(
                value["score_thresholds"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetResilienceScoreRequest:
    out: GetResilienceScoreRequest = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    else:
        out["service_arn"] = ""
    if data.get("signals") is not None:
        import capo_resiliencehubv2.types.scoring_signals

        out["signals"] = capo_resiliencehubv2.types.scoring_signals.deserialize_json(
            data["signals"]
        )
    if data.get("scoreThresholds") is not None:
        import capo_resiliencehubv2.types.score_thresholds

        out["score_thresholds"] = (
            capo_resiliencehubv2.types.score_thresholds.deserialize_json(
                data["scoreThresholds"]
            )
        )
    return out
