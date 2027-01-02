"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ConsolidatedPolicyCustom``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.additional_analyses
    import capo_cleanrooms.types.aggregation_threshold_list
    import capo_cleanrooms.types.allowed_additional_analyses
    import capo_cleanrooms.types.allowed_analyses_list
    import capo_cleanrooms.types.allowed_analysis_provider_list
    import capo_cleanrooms.types.allowed_result_receivers
    import capo_cleanrooms.types.analysis_rule_column_list
    import capo_cleanrooms.types.comparison_controls
    import capo_cleanrooms.types.differential_privacy_configuration


class ConsolidatedPolicyCustom(TypedDict, closed=True):
    allowed_analyses: "capo_cleanrooms.types.allowed_analyses_list.AllowedAnalysesList"
    """<p> The allowed analyses.</p>"""
    allowed_analysis_providers: NotRequired[
        "capo_cleanrooms.types.allowed_analysis_provider_list.AllowedAnalysisProviderList"
    ]
    """<p> The allowed analysis providers.</p>"""
    additional_analyses: NotRequired[
        "capo_cleanrooms.types.additional_analyses.AdditionalAnalyses"
    ]
    """<p> Additional analyses for the consolidated policy.</p>"""
    disallowed_output_columns: NotRequired[
        "capo_cleanrooms.types.analysis_rule_column_list.AnalysisRuleColumnList"
    ]
    """<p> Disallowed output columns</p>"""
    differential_privacy: NotRequired[
        "capo_cleanrooms.types.differential_privacy_configuration.DifferentialPrivacyConfiguration"
    ]
    aggregation_thresholds: NotRequired[
        "capo_cleanrooms.types.aggregation_threshold_list.AggregationThresholdList"
    ]
    """<p> The aggregation thresholds for the consolidated policy.</p>"""
    comparison_controls: NotRequired[
        "capo_cleanrooms.types.comparison_controls.ComparisonControls"
    ]
    """<p> The comparison controls for the consolidated policy.</p>"""
    allowed_result_receivers: NotRequired[
        "capo_cleanrooms.types.allowed_result_receivers.AllowedResultReceivers"
    ]
    """<p> The allowed result receivers.</p>"""
    allowed_additional_analyses: NotRequired[
        "capo_cleanrooms.types.allowed_additional_analyses.AllowedAdditionalAnalyses"
    ]
    """<p> The additional analyses allowed by the consolidated policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConsolidatedPolicyCustom:
    out: ConsolidatedPolicyCustom = {}  # type: ignore[typeddict-item]
    if data.get("allowedAnalyses") is not None:
        import capo_cleanrooms.types.allowed_analyses_list

        out["allowed_analyses"] = (
            capo_cleanrooms.types.allowed_analyses_list._deserialize_json(
                data["allowedAnalyses"]
            )
        )
    else:
        out["allowed_analyses"] = []
    if data.get("allowedAnalysisProviders") is not None:
        import capo_cleanrooms.types.allowed_analysis_provider_list

        out["allowed_analysis_providers"] = (
            capo_cleanrooms.types.allowed_analysis_provider_list._deserialize_json(
                data["allowedAnalysisProviders"]
            )
        )
    if data.get("additionalAnalyses") is not None:
        import capo_cleanrooms.types.additional_analyses

        out["additional_analyses"] = (
            capo_cleanrooms.types.additional_analyses._deserialize_json(
                data["additionalAnalyses"]
            )
        )
    if data.get("disallowedOutputColumns") is not None:
        import capo_cleanrooms.types.analysis_rule_column_list

        out["disallowed_output_columns"] = (
            capo_cleanrooms.types.analysis_rule_column_list._deserialize_json(
                data["disallowedOutputColumns"]
            )
        )
    if data.get("differentialPrivacy") is not None:
        import capo_cleanrooms.types.differential_privacy_configuration

        out["differential_privacy"] = (
            capo_cleanrooms.types.differential_privacy_configuration._deserialize_json(
                data["differentialPrivacy"]
            )
        )
    if data.get("aggregationThresholds") is not None:
        import capo_cleanrooms.types.aggregation_threshold_list

        out["aggregation_thresholds"] = (
            capo_cleanrooms.types.aggregation_threshold_list._deserialize_json(
                data["aggregationThresholds"]
            )
        )
    if data.get("comparisonControls") is not None:
        import capo_cleanrooms.types.comparison_controls

        out["comparison_controls"] = (
            capo_cleanrooms.types.comparison_controls._deserialize_json(
                data["comparisonControls"]
            )
        )
    if data.get("allowedResultReceivers") is not None:
        import capo_cleanrooms.types.allowed_result_receivers

        out["allowed_result_receivers"] = (
            capo_cleanrooms.types.allowed_result_receivers._deserialize_json(
                data["allowedResultReceivers"]
            )
        )
    if data.get("allowedAdditionalAnalyses") is not None:
        import capo_cleanrooms.types.allowed_additional_analyses

        out["allowed_additional_analyses"] = (
            capo_cleanrooms.types.allowed_additional_analyses._deserialize_json(
                data["allowedAdditionalAnalyses"]
            )
        )
    return out
