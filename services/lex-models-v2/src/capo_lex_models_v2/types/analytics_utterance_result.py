"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsUtteranceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_bin_keys
    import capo_lex_models_v2.types.analytics_utterance_attribute_results
    import capo_lex_models_v2.types.analytics_utterance_group_by_keys
    import capo_lex_models_v2.types.analytics_utterance_metric_results


class AnalyticsUtteranceResult(TypedDict, closed=True):
    bin_keys: NotRequired[
        "capo_lex_models_v2.types.analytics_bin_keys.AnalyticsBinKeys"
    ]
    """<p>A list of objects containing the criteria you requested for binning results and the values of the bins.</p>"""
    group_by_keys: NotRequired[
        "capo_lex_models_v2.types.analytics_utterance_group_by_keys.AnalyticsUtteranceGroupByKeys"
    ]
    """<p>A list of objects containing the criteria you requested for grouping results and the values of the bins.</p>"""
    metrics_results: NotRequired[
        "capo_lex_models_v2.types.analytics_utterance_metric_results.AnalyticsUtteranceMetricResults"
    ]
    """<p>A list of objects, each of which contains a metric you want to list, the statistic for the metric you want to return, and the method by which to organize the results.</p>"""
    attribute_results: NotRequired[
        "capo_lex_models_v2.types.analytics_utterance_attribute_results.AnalyticsUtteranceAttributeResults"
    ]
    """<p>A list of objects containing information about the last used intent at the time of an utterance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalyticsUtteranceResult:
    out: AnalyticsUtteranceResult = {}  # type: ignore[typeddict-item]
    if data.get("binKeys") is not None:
        import capo_lex_models_v2.types.analytics_bin_keys

        out["bin_keys"] = capo_lex_models_v2.types.analytics_bin_keys._deserialize_json(
            data["binKeys"]
        )
    if data.get("groupByKeys") is not None:
        import capo_lex_models_v2.types.analytics_utterance_group_by_keys

        out["group_by_keys"] = (
            capo_lex_models_v2.types.analytics_utterance_group_by_keys._deserialize_json(
                data["groupByKeys"]
            )
        )
    if data.get("metricsResults") is not None:
        import capo_lex_models_v2.types.analytics_utterance_metric_results

        out["metrics_results"] = (
            capo_lex_models_v2.types.analytics_utterance_metric_results._deserialize_json(
                data["metricsResults"]
            )
        )
    if data.get("attributeResults") is not None:
        import capo_lex_models_v2.types.analytics_utterance_attribute_results

        out["attribute_results"] = (
            capo_lex_models_v2.types.analytics_utterance_attribute_results._deserialize_json(
                data["attributeResults"]
            )
        )
    return out
