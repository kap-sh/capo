"""Generated from Smithy shape ``com.amazonaws.cleanrooms#IntermediateTableAnalysisRuleCustom``."""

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


class IntermediateTableAnalysisRuleCustom(TypedDict, closed=True):
    allowed_analyses: NotRequired[
        "capo_cleanrooms.types.allowed_analyses_list.AllowedAnalysesList"
    ]
    """<p>The list of allowed analyses that can be performed on the intermediate table.</p>"""
    additional_analyses: NotRequired[
        "capo_cleanrooms.types.additional_analyses.AdditionalAnalyses"
    ]
    """<p>The setting that controls whether additional analyses are allowed on the intermediate table.</p>"""
    allowed_additional_analyses: NotRequired[
        "capo_cleanrooms.types.allowed_additional_analyses.AllowedAdditionalAnalyses"
    ]
    """<p>The list of allowed additional analyses for the intermediate table.</p>"""
    allowed_analysis_providers: NotRequired[
        "capo_cleanrooms.types.allowed_analysis_provider_list.AllowedAnalysisProviderList"
    ]
    """<p>The list of Amazon Web Services account IDs for the allowed analysis providers.</p>"""
    allowed_result_receivers: NotRequired[
        "capo_cleanrooms.types.allowed_result_receivers.AllowedResultReceivers"
    ]
    """<p>The list of Amazon Web Services account IDs that are allowed to receive results from queries run on the intermediate table.</p>"""
    differential_privacy: NotRequired[
        "capo_cleanrooms.types.differential_privacy_configuration.DifferentialPrivacyConfiguration"
    ]
    disallowed_output_columns: NotRequired[
        "capo_cleanrooms.types.analysis_rule_column_list.AnalysisRuleColumnList"
    ]
    """<p>The list of columns that are not allowed in the query output.</p>"""
    aggregation_thresholds: NotRequired[
        "capo_cleanrooms.types.aggregation_threshold_list.AggregationThresholdList"
    ]
    """<p>The aggregation thresholds that each query output group must satisfy. Clean Rooms filters out any group that represents fewer than the specified number of distinct identities. You can specify at most one threshold. You can't use aggregation thresholds with differential privacy, or when <code>allowedAnalyses</code> allows only jobs.</p>"""
    comparison_controls: NotRequired[
        "capo_cleanrooms.types.comparison_controls.ComparisonControls"
    ]
    """<p>The controls that restrict how a query can compare the columns in the intermediate table. You can't use comparison controls with differential privacy, or when <code>allowedAnalyses</code> allows only jobs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IntermediateTableAnalysisRuleCustom) -> dict:
    out: dict = {}
    if "allowed_analyses" in value:
        import capo_cleanrooms.types.allowed_analyses_list

        out["allowedAnalyses"] = (
            capo_cleanrooms.types.allowed_analyses_list._serialize_json(
                value["allowed_analyses"]
            )
        )
    if "additional_analyses" in value:
        import capo_cleanrooms.types.additional_analyses

        out["additionalAnalyses"] = (
            capo_cleanrooms.types.additional_analyses._serialize_json(
                value["additional_analyses"]
            )
        )
    if "allowed_additional_analyses" in value:
        import capo_cleanrooms.types.allowed_additional_analyses

        out["allowedAdditionalAnalyses"] = (
            capo_cleanrooms.types.allowed_additional_analyses._serialize_json(
                value["allowed_additional_analyses"]
            )
        )
    if "allowed_analysis_providers" in value:
        import capo_cleanrooms.types.allowed_analysis_provider_list

        out["allowedAnalysisProviders"] = (
            capo_cleanrooms.types.allowed_analysis_provider_list._serialize_json(
                value["allowed_analysis_providers"]
            )
        )
    if "allowed_result_receivers" in value:
        import capo_cleanrooms.types.allowed_result_receivers

        out["allowedResultReceivers"] = (
            capo_cleanrooms.types.allowed_result_receivers._serialize_json(
                value["allowed_result_receivers"]
            )
        )
    if "differential_privacy" in value:
        import capo_cleanrooms.types.differential_privacy_configuration

        out["differentialPrivacy"] = (
            capo_cleanrooms.types.differential_privacy_configuration._serialize_json(
                value["differential_privacy"]
            )
        )
    if "disallowed_output_columns" in value:
        import capo_cleanrooms.types.analysis_rule_column_list

        out["disallowedOutputColumns"] = (
            capo_cleanrooms.types.analysis_rule_column_list._serialize_json(
                value["disallowed_output_columns"]
            )
        )
    if "aggregation_thresholds" in value:
        import capo_cleanrooms.types.aggregation_threshold_list

        out["aggregationThresholds"] = (
            capo_cleanrooms.types.aggregation_threshold_list._serialize_json(
                value["aggregation_thresholds"]
            )
        )
    if "comparison_controls" in value:
        import capo_cleanrooms.types.comparison_controls

        out["comparisonControls"] = (
            capo_cleanrooms.types.comparison_controls._serialize_json(
                value["comparison_controls"]
            )
        )
    return out


def _deserialize_json(data: dict) -> IntermediateTableAnalysisRuleCustom:
    out: IntermediateTableAnalysisRuleCustom = {}  # type: ignore[typeddict-item]
    if data.get("allowedAnalyses") is not None:
        import capo_cleanrooms.types.allowed_analyses_list

        out["allowed_analyses"] = (
            capo_cleanrooms.types.allowed_analyses_list._deserialize_json(
                data["allowedAnalyses"]
            )
        )
    if data.get("additionalAnalyses") is not None:
        import capo_cleanrooms.types.additional_analyses

        out["additional_analyses"] = (
            capo_cleanrooms.types.additional_analyses._deserialize_json(
                data["additionalAnalyses"]
            )
        )
    if data.get("allowedAdditionalAnalyses") is not None:
        import capo_cleanrooms.types.allowed_additional_analyses

        out["allowed_additional_analyses"] = (
            capo_cleanrooms.types.allowed_additional_analyses._deserialize_json(
                data["allowedAdditionalAnalyses"]
            )
        )
    if data.get("allowedAnalysisProviders") is not None:
        import capo_cleanrooms.types.allowed_analysis_provider_list

        out["allowed_analysis_providers"] = (
            capo_cleanrooms.types.allowed_analysis_provider_list._deserialize_json(
                data["allowedAnalysisProviders"]
            )
        )
    if data.get("allowedResultReceivers") is not None:
        import capo_cleanrooms.types.allowed_result_receivers

        out["allowed_result_receivers"] = (
            capo_cleanrooms.types.allowed_result_receivers._deserialize_json(
                data["allowedResultReceivers"]
            )
        )
    if data.get("differentialPrivacy") is not None:
        import capo_cleanrooms.types.differential_privacy_configuration

        out["differential_privacy"] = (
            capo_cleanrooms.types.differential_privacy_configuration._deserialize_json(
                data["differentialPrivacy"]
            )
        )
    if data.get("disallowedOutputColumns") is not None:
        import capo_cleanrooms.types.analysis_rule_column_list

        out["disallowed_output_columns"] = (
            capo_cleanrooms.types.analysis_rule_column_list._deserialize_json(
                data["disallowedOutputColumns"]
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
    return out
