"""Generated from Smithy shape ``com.amazonaws.xray#InsightSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.anomalous_service_list
    import capo_xray.types.group_arn
    import capo_xray.types.group_name
    import capo_xray.types.insight_category_list
    import capo_xray.types.insight_id
    import capo_xray.types.insight_state
    import capo_xray.types.insight_summary_text
    import capo_xray.types.request_impact_statistics
    import capo_xray.types.service_id
    import capo_xray.types.timestamp


class InsightSummary(TypedDict, closed=True):
    insight_id: NotRequired["capo_xray.types.insight_id.InsightId"]
    """<p>The insights unique identifier. </p>"""
    group_arn: NotRequired["capo_xray.types.group_arn.GroupARN"]
    """<p>The Amazon Resource Name (ARN) of the group that the insight belongs to.</p>"""
    group_name: NotRequired["capo_xray.types.group_name.GroupName"]
    """<p>The name of the group that the insight belongs to.</p>"""
    root_cause_service_id: NotRequired["capo_xray.types.service_id.ServiceId"]
    categories: NotRequired["capo_xray.types.insight_category_list.InsightCategoryList"]
    """<p> Categories The categories that label and describe the type of insight.</p>"""
    state: NotRequired["capo_xray.types.insight_state.InsightState"]
    """<p>The current state of the insight.</p>"""
    start_time: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>The time, in Unix seconds, at which the insight began.</p>"""
    end_time: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>The time, in Unix seconds, at which the insight ended.</p>"""
    summary: NotRequired["capo_xray.types.insight_summary_text.InsightSummaryText"]
    """<p>A brief description of the insight.</p>"""
    client_request_impact_statistics: NotRequired[
        "capo_xray.types.request_impact_statistics.RequestImpactStatistics"
    ]
    """<p>The impact statistics of the client side service. This includes the number of requests to the client service and whether the requests were faults or okay. </p>"""
    root_cause_service_request_impact_statistics: NotRequired[
        "capo_xray.types.request_impact_statistics.RequestImpactStatistics"
    ]
    """<p>The impact statistics of the root cause service. This includes the number of requests to the client service and whether the requests were faults or okay. </p>"""
    top_anomalous_services: NotRequired[
        "capo_xray.types.anomalous_service_list.AnomalousServiceList"
    ]
    """<p>The service within the insight that is most impacted by the incident.</p>"""
    last_update_time: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>The time, in Unix seconds, that the insight was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InsightSummary:
    out: InsightSummary = {}  # type: ignore[typeddict-item]
    if data.get("InsightId") is not None:
        out["insight_id"] = data["InsightId"]
    if data.get("GroupARN") is not None:
        out["group_arn"] = data["GroupARN"]
    if data.get("GroupName") is not None:
        out["group_name"] = data["GroupName"]
    if data.get("RootCauseServiceId") is not None:
        import capo_xray.types.service_id

        out["root_cause_service_id"] = capo_xray.types.service_id._deserialize_json(
            data["RootCauseServiceId"]
        )
    if data.get("Categories") is not None:
        import capo_xray.types.insight_category_list

        out["categories"] = capo_xray.types.insight_category_list._deserialize_json(
            data["Categories"]
        )
    if data.get("State") is not None:
        import capo_xray.types.insight_state

        out["state"] = capo_xray.types.insight_state._deserialize_json(data["State"])
    if data.get("StartTime") is not None:
        import capo_xray.types.timestamp

        out["start_time"] = capo_xray.types.timestamp._deserialize_json(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_xray.types.timestamp

        out["end_time"] = capo_xray.types.timestamp._deserialize_json(data["EndTime"])
    if data.get("Summary") is not None:
        out["summary"] = data["Summary"]
    if data.get("ClientRequestImpactStatistics") is not None:
        import capo_xray.types.request_impact_statistics

        out["client_request_impact_statistics"] = (
            capo_xray.types.request_impact_statistics._deserialize_json(
                data["ClientRequestImpactStatistics"]
            )
        )
    if data.get("RootCauseServiceRequestImpactStatistics") is not None:
        import capo_xray.types.request_impact_statistics

        out["root_cause_service_request_impact_statistics"] = (
            capo_xray.types.request_impact_statistics._deserialize_json(
                data["RootCauseServiceRequestImpactStatistics"]
            )
        )
    if data.get("TopAnomalousServices") is not None:
        import capo_xray.types.anomalous_service_list

        out["top_anomalous_services"] = (
            capo_xray.types.anomalous_service_list._deserialize_json(
                data["TopAnomalousServices"]
            )
        )
    if data.get("LastUpdateTime") is not None:
        import capo_xray.types.timestamp

        out["last_update_time"] = capo_xray.types.timestamp._deserialize_json(
            data["LastUpdateTime"]
        )
    return out
