"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListIntentStageMetricsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_bin_by_list
    import capo_lex_models_v2.types.analytics_intent_stage_filters
    import capo_lex_models_v2.types.analytics_intent_stage_group_by_list
    import capo_lex_models_v2.types.analytics_intent_stage_metrics
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.max_results
    import capo_lex_models_v2.types.next_token
    import capo_lex_models_v2.types.timestamp


class ListIntentStageMetricsRequest(TypedDict, closed=True):
    bot_id: "capo_lex_models_v2.types.id.Id"
    """<p>The identifier for the bot for which you want to retrieve intent stage metrics.</p>"""
    start_date_time: "capo_lex_models_v2.types.timestamp.Timestamp"
    """<p>The date and time that marks the beginning of the range of time for which you want to see intent stage metrics.</p>"""
    end_date_time: "capo_lex_models_v2.types.timestamp.Timestamp"
    """<p>The date and time that marks the end of the range of time for which you want to see intent stage metrics.</p>"""
    metrics: "capo_lex_models_v2.types.analytics_intent_stage_metrics.AnalyticsIntentStageMetrics"
    """<p>A list of objects, each of which contains a metric you want to list, the statistic for the metric you want to return, and the method by which to organize the results.</p>"""
    bin_by: NotRequired[
        "capo_lex_models_v2.types.analytics_bin_by_list.AnalyticsBinByList"
    ]
    """<p>A list of objects, each of which contains specifications for organizing the results by time.</p>"""
    group_by: NotRequired[
        "capo_lex_models_v2.types.analytics_intent_stage_group_by_list.AnalyticsIntentStageGroupByList"
    ]
    """<p>A list of objects, each of which specifies how to group the results. You can group by the following criteria:</p> <ul> <li> <p> <code>IntentStageName</code> – The name of the intent stage.</p> </li> <li> <p> <code>SwitchedToIntent</code> – The intent to which the conversation was switched (if any).</p> </li> </ul>"""
    filters: NotRequired[
        "capo_lex_models_v2.types.analytics_intent_stage_filters.AnalyticsIntentStageFilters"
    ]
    """<p>A list of objects, each of which describes a condition by which you want to filter the results.</p>"""
    max_results: NotRequired["capo_lex_models_v2.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in each page of results. If there are fewer results than the maximum page size, only the actual number of results are returned.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>If the response from the ListIntentStageMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.</p> <p>Use the returned token in the nextToken parameter of a ListIntentStageMetrics request to return the next page of results. For a complete set of results, call the ListIntentStageMetrics operation until the nextToken returned in the response is null.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListIntentStageMetricsRequest) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.timestamp

    out["startDateTime"] = capo_lex_models_v2.types.timestamp.serialize_json(
        value["start_date_time"]
    )
    import capo_lex_models_v2.types.timestamp

    out["endDateTime"] = capo_lex_models_v2.types.timestamp.serialize_json(
        value["end_date_time"]
    )
    import capo_lex_models_v2.types.analytics_intent_stage_metrics

    out["metrics"] = (
        capo_lex_models_v2.types.analytics_intent_stage_metrics.serialize_json(
            value["metrics"]
        )
    )
    if "bin_by" in value:
        import capo_lex_models_v2.types.analytics_bin_by_list

        out["binBy"] = capo_lex_models_v2.types.analytics_bin_by_list.serialize_json(
            value["bin_by"]
        )
    if "group_by" in value:
        import capo_lex_models_v2.types.analytics_intent_stage_group_by_list

        out["groupBy"] = (
            capo_lex_models_v2.types.analytics_intent_stage_group_by_list.serialize_json(
                value["group_by"]
            )
        )
    if "filters" in value:
        import capo_lex_models_v2.types.analytics_intent_stage_filters

        out["filters"] = (
            capo_lex_models_v2.types.analytics_intent_stage_filters.serialize_json(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListIntentStageMetricsRequest:
    out: ListIntentStageMetricsRequest = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    else:
        out["bot_id"] = ""
    if data.get("startDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["start_date_time"] = capo_lex_models_v2.types.timestamp.deserialize_json(
            data["startDateTime"]
        )
    else:
        import datetime

        out["start_date_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("endDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["end_date_time"] = capo_lex_models_v2.types.timestamp.deserialize_json(
            data["endDateTime"]
        )
    else:
        import datetime

        out["end_date_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("metrics") is not None:
        import capo_lex_models_v2.types.analytics_intent_stage_metrics

        out["metrics"] = (
            capo_lex_models_v2.types.analytics_intent_stage_metrics.deserialize_json(
                data["metrics"]
            )
        )
    else:
        out["metrics"] = []
    if data.get("binBy") is not None:
        import capo_lex_models_v2.types.analytics_bin_by_list

        out["bin_by"] = capo_lex_models_v2.types.analytics_bin_by_list.deserialize_json(
            data["binBy"]
        )
    if data.get("groupBy") is not None:
        import capo_lex_models_v2.types.analytics_intent_stage_group_by_list

        out["group_by"] = (
            capo_lex_models_v2.types.analytics_intent_stage_group_by_list.deserialize_json(
                data["groupBy"]
            )
        )
    if data.get("filters") is not None:
        import capo_lex_models_v2.types.analytics_intent_stage_filters

        out["filters"] = (
            capo_lex_models_v2.types.analytics_intent_stage_filters.deserialize_json(
                data["filters"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
