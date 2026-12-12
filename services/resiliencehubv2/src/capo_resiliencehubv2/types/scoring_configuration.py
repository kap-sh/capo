"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ScoringConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.enablement_status
    import capo_resiliencehubv2.types.score_thresholds
    import capo_resiliencehubv2.types.scoring_configuration_scope
    import capo_resiliencehubv2.types.scoring_configuration_source
    import capo_resiliencehubv2.types.scoring_signals


class ScoringConfiguration(TypedDict, closed=True):
    status: "capo_resiliencehubv2.types.enablement_status.EnablementStatus"
    """<p>The enablement status of scoring for the account.</p>"""
    scope: NotRequired[
        "capo_resiliencehubv2.types.scoring_configuration_scope.ScoringConfigurationScope"
    ]
    """<p>The scope of the scoring configuration.</p>"""
    source: NotRequired[
        "capo_resiliencehubv2.types.scoring_configuration_source.ScoringConfigurationSource"
    ]
    """<p>The source of the active scoring configuration.</p>"""
    signals: NotRequired["capo_resiliencehubv2.types.scoring_signals.ScoringSignals"]
    """<p>The settings of the signals that contribute to the resilience score.</p>"""
    score_thresholds: NotRequired[
        "capo_resiliencehubv2.types.score_thresholds.ScoreThresholds"
    ]
    """<p>The score thresholds that define the score bands.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the configuration was last updated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ScoringConfiguration) -> dict:
    out: dict = {}
    import capo_resiliencehubv2.types.enablement_status

    out["status"] = capo_resiliencehubv2.types.enablement_status.serialize_json(
        value["status"]
    )
    if "scope" in value:
        import capo_resiliencehubv2.types.scoring_configuration_scope

        out["scope"] = (
            capo_resiliencehubv2.types.scoring_configuration_scope.serialize_json(
                value["scope"]
            )
        )
    if "source" in value:
        import capo_resiliencehubv2.types.scoring_configuration_source

        out["source"] = (
            capo_resiliencehubv2.types.scoring_configuration_source.serialize_json(
                value["source"]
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
    if "updated_at" in value:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["updatedAt"] = capo_resiliencehubv2.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> ScoringConfiguration:
    out: ScoringConfiguration = {}  # type: ignore[typeddict-item]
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
    if data.get("source") is not None:
        import capo_resiliencehubv2.types.scoring_configuration_source

        out["source"] = (
            capo_resiliencehubv2.types.scoring_configuration_source.deserialize_json(
                data["source"]
            )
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
    if data.get("updatedAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["updated_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["updatedAt"]
            )
        )
    return out
