"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#PutScoringConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.enablement_status
    import capo_resiliencehubv2.types.score_thresholds
    import capo_resiliencehubv2.types.scoring_configuration_scope
    import capo_resiliencehubv2.types.scoring_signals


class PutScoringConfigurationRequest(TypedDict, closed=True):
    status: "capo_resiliencehubv2.types.enablement_status.EnablementStatus"
    """<p>The enablement status of scoring for your account.</p>"""
    scope: "capo_resiliencehubv2.types.scoring_configuration_scope.ScoringConfigurationScope"
    """<p>The scope of the scoring configuration.</p>"""
    signals: NotRequired["capo_resiliencehubv2.types.scoring_signals.ScoringSignals"]
    """<p>The settings of the signals that contribute to the resilience score.</p>"""
    score_thresholds: NotRequired[
        "capo_resiliencehubv2.types.score_thresholds.ScoreThresholds"
    ]
    """<p>The score thresholds that define the score bands.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutScoringConfigurationRequest) -> dict:
    out: dict = {}
    import capo_resiliencehubv2.types.enablement_status

    out["status"] = capo_resiliencehubv2.types.enablement_status.serialize_json(
        value["status"]
    )
    import capo_resiliencehubv2.types.scoring_configuration_scope

    out["scope"] = (
        capo_resiliencehubv2.types.scoring_configuration_scope.serialize_json(
            value["scope"]
        )
    )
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


def deserialize_json(data: dict) -> PutScoringConfigurationRequest:
    out: PutScoringConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_resiliencehubv2.types.enablement_status

        out["status"] = capo_resiliencehubv2.types.enablement_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_resiliencehubv2.types.enablement_status.EnablementStatus", ""
        )
    if data.get("scope") is not None:
        import capo_resiliencehubv2.types.scoring_configuration_scope

        out["scope"] = (
            capo_resiliencehubv2.types.scoring_configuration_scope.deserialize_json(
                data["scope"]
            )
        )
    else:
        import typing

        out["scope"] = typing.cast(
            "capo_resiliencehubv2.types.scoring_configuration_scope.ScoringConfigurationScope",
            "",
        )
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
