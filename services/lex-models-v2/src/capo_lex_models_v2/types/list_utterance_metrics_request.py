"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListUtteranceMetricsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_bin_by_list
    import capo_lex_models_v2.types.analytics_utterance_attributes
    import capo_lex_models_v2.types.analytics_utterance_filters
    import capo_lex_models_v2.types.analytics_utterance_group_by_list
    import capo_lex_models_v2.types.analytics_utterance_metrics
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.max_results
    import capo_lex_models_v2.types.next_token
    import capo_lex_models_v2.types.timestamp


class ListUtteranceMetricsRequest(TypedDict, closed=True):
    bot_id: "capo_lex_models_v2.types.id.Id"
    """<p>The identifier for the bot for which you want to retrieve utterance metrics.</p>"""
    start_date_time: "capo_lex_models_v2.types.timestamp.Timestamp"
    """<p>The date and time that marks the beginning of the range of time for which you want to see utterance metrics.</p>"""
    end_date_time: "capo_lex_models_v2.types.timestamp.Timestamp"
    """<p>The date and time that marks the end of the range of time for which you want to see utterance metrics.</p>"""
    metrics: (
        "capo_lex_models_v2.types.analytics_utterance_metrics.AnalyticsUtteranceMetrics"
    )
    """<p>A list of objects, each of which contains a metric you want to list, the statistic for the metric you want to return, and the method by which to organize the results.</p>"""
    bin_by: NotRequired[
        "capo_lex_models_v2.types.analytics_bin_by_list.AnalyticsBinByList"
    ]
    """<p>A list of objects, each of which contains specifications for organizing the results by time.</p>"""
    group_by: NotRequired[
        "capo_lex_models_v2.types.analytics_utterance_group_by_list.AnalyticsUtteranceGroupByList"
    ]
    """<p>A list of objects, each of which specifies how to group the results. You can group by the following criteria:</p> <ul> <li> <p> <code>UtteranceText</code> – The transcription of the utterance.</p> </li> <li> <p> <code>UtteranceState</code> – The state of the utterance. The possible states are detailed in <a href="https://docs.aws.amazon.com/analytics-key-definitions-utterances">Key definitions</a> in the user guide.</p> </li> </ul>"""
    attributes: NotRequired[
        "capo_lex_models_v2.types.analytics_utterance_attributes.AnalyticsUtteranceAttributes"
    ]
    """<p>A list containing attributes related to the utterance that you want the response to return. The following attributes are possible:</p> <ul> <li> <p> <code>LastUsedIntent</code> – The last used intent at the time of the utterance.</p> </li> </ul>"""
    filters: NotRequired[
        "capo_lex_models_v2.types.analytics_utterance_filters.AnalyticsUtteranceFilters"
    ]
    """<p>A list of objects, each of which describes a condition by which you want to filter the results.</p>"""
    max_results: NotRequired["capo_lex_models_v2.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in each page of results. If there are fewer results than the maximum page size, only the actual number of results are returned.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>If the response from the ListUtteranceMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.</p> <p>Use the returned token in the nextToken parameter of a ListUtteranceMetrics request to return the next page of results. For a complete set of results, call the ListUtteranceMetrics operation until the nextToken returned in the response is null.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListUtteranceMetricsRequest) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.timestamp

    out["startDateTime"] = capo_lex_models_v2.types.timestamp._serialize_json(
        value["start_date_time"]
    )
    import capo_lex_models_v2.types.timestamp

    out["endDateTime"] = capo_lex_models_v2.types.timestamp._serialize_json(
        value["end_date_time"]
    )
    import capo_lex_models_v2.types.analytics_utterance_metrics

    out["metrics"] = (
        capo_lex_models_v2.types.analytics_utterance_metrics._serialize_json(
            value["metrics"]
        )
    )
    if "bin_by" in value:
        import capo_lex_models_v2.types.analytics_bin_by_list

        out["binBy"] = capo_lex_models_v2.types.analytics_bin_by_list._serialize_json(
            value["bin_by"]
        )
    if "group_by" in value:
        import capo_lex_models_v2.types.analytics_utterance_group_by_list

        out["groupBy"] = (
            capo_lex_models_v2.types.analytics_utterance_group_by_list._serialize_json(
                value["group_by"]
            )
        )
    if "attributes" in value:
        import capo_lex_models_v2.types.analytics_utterance_attributes

        out["attributes"] = (
            capo_lex_models_v2.types.analytics_utterance_attributes._serialize_json(
                value["attributes"]
            )
        )
    if "filters" in value:
        import capo_lex_models_v2.types.analytics_utterance_filters

        out["filters"] = (
            capo_lex_models_v2.types.analytics_utterance_filters._serialize_json(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
