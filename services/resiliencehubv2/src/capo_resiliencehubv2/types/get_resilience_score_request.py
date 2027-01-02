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
def _serialize_json(value: GetResilienceScoreRequest) -> dict:
    out: dict = {}
    out["serviceArn"] = value["service_arn"]
    if "signals" in value:
        import capo_resiliencehubv2.types.scoring_signals

        out["signals"] = capo_resiliencehubv2.types.scoring_signals._serialize_json(
            value["signals"]
        )
    if "score_thresholds" in value:
        import capo_resiliencehubv2.types.score_thresholds

        out["scoreThresholds"] = (
            capo_resiliencehubv2.types.score_thresholds._serialize_json(
                value["score_thresholds"]
            )
        )
    return out
