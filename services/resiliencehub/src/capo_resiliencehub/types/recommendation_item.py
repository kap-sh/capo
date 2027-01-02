"""Generated from Smithy shape ``com.amazonaws.resiliencehub#RecommendationItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.alarm
    import capo_resiliencehub.types.aws_region
    import capo_resiliencehub.types.boolean_optional
    import capo_resiliencehub.types.customer_id
    import capo_resiliencehub.types.exclude_recommendation_reason
    import capo_resiliencehub.types.experiment
    import capo_resiliencehub.types.string500


class RecommendationItem(TypedDict, closed=True):
    resource_id: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>Identifier of the resource.</p>"""
    target_account_id: NotRequired["capo_resiliencehub.types.customer_id.CustomerId"]
    """<p>Identifier of the target account.</p>"""
    target_region: NotRequired["capo_resiliencehub.types.aws_region.AwsRegion"]
    """<p>The target region.</p>"""
    already_implemented: NotRequired[
        "capo_resiliencehub.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies if the recommendation has already been implemented.</p>"""
    excluded: NotRequired["capo_resiliencehub.types.boolean_optional.BooleanOptional"]
    """<p>Indicates if an operational recommendation item is excluded.</p>"""
    exclude_reason: NotRequired[
        "capo_resiliencehub.types.exclude_recommendation_reason.ExcludeRecommendationReason"
    ]
    """<p>Indicates the reason for excluding an operational recommendation.</p>"""
    latest_discovered_experiment: NotRequired[
        "capo_resiliencehub.types.experiment.Experiment"
    ]
    """<p>Indicates the experiment created in FIS that was discovered by Resilience Hub, which matches the recommendation.</p>"""
    discovered_alarm: NotRequired["capo_resiliencehub.types.alarm.Alarm"]
    """<p>Indicates the previously implemented Amazon CloudWatch alarm discovered by Resilience Hub.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendationItem:
    out: RecommendationItem = {}  # type: ignore[typeddict-item]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("targetAccountId") is not None:
        out["target_account_id"] = data["targetAccountId"]
    if data.get("targetRegion") is not None:
        out["target_region"] = data["targetRegion"]
    if data.get("alreadyImplemented") is not None:
        out["already_implemented"] = data["alreadyImplemented"]
    if data.get("excluded") is not None:
        out["excluded"] = data["excluded"]
    if data.get("excludeReason") is not None:
        import capo_resiliencehub.types.exclude_recommendation_reason

        out["exclude_reason"] = (
            capo_resiliencehub.types.exclude_recommendation_reason._deserialize_json(
                data["excludeReason"]
            )
        )
    if data.get("latestDiscoveredExperiment") is not None:
        import capo_resiliencehub.types.experiment

        out["latest_discovered_experiment"] = (
            capo_resiliencehub.types.experiment._deserialize_json(
                data["latestDiscoveredExperiment"]
            )
        )
    if data.get("discoveredAlarm") is not None:
        import capo_resiliencehub.types.alarm

        out["discovered_alarm"] = capo_resiliencehub.types.alarm._deserialize_json(
            data["discoveredAlarm"]
        )
    return out
