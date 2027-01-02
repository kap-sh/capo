"""Generated from Smithy shape ``com.amazonaws.devopsguru#ListEventsFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.event_class
    import capo_devops_guru.types.event_data_source
    import capo_devops_guru.types.event_source
    import capo_devops_guru.types.event_time_range
    import capo_devops_guru.types.insight_id
    import capo_devops_guru.types.resource_collection


class ListEventsFilters(TypedDict, closed=True):
    insight_id: NotRequired["capo_devops_guru.types.insight_id.InsightId"]
    """<p> An ID of an insight that is related to the events you want to filter for. </p>"""
    event_time_range: NotRequired[
        "capo_devops_guru.types.event_time_range.EventTimeRange"
    ]
    """<p> A time range during which you want the filtered events to have occurred. </p>"""
    event_class: NotRequired["capo_devops_guru.types.event_class.EventClass"]
    """<p> The class of the events you want to filter for, such as an infrastructure change, a deployment, or a schema change. </p>"""
    event_source: NotRequired["capo_devops_guru.types.event_source.EventSource"]
    """<p> The Amazon Web Services source that emitted the events you want to filter for. </p>"""
    data_source: NotRequired["capo_devops_guru.types.event_data_source.EventDataSource"]
    """<p> The source, <code>AWS_CLOUD_TRAIL</code> or <code>AWS_CODE_DEPLOY</code>, of the events you want returned. </p>"""
    resource_collection: NotRequired[
        "capo_devops_guru.types.resource_collection.ResourceCollection"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: ListEventsFilters) -> dict:
    out: dict = {}
    if "insight_id" in value:
        out["InsightId"] = value["insight_id"]
    if "event_time_range" in value:
        import capo_devops_guru.types.event_time_range

        out["EventTimeRange"] = capo_devops_guru.types.event_time_range._serialize_json(
            value["event_time_range"]
        )
    if "event_class" in value:
        import capo_devops_guru.types.event_class

        out["EventClass"] = capo_devops_guru.types.event_class._serialize_json(
            value["event_class"]
        )
    if "event_source" in value:
        out["EventSource"] = value["event_source"]
    if "data_source" in value:
        import capo_devops_guru.types.event_data_source

        out["DataSource"] = capo_devops_guru.types.event_data_source._serialize_json(
            value["data_source"]
        )
    if "resource_collection" in value:
        import capo_devops_guru.types.resource_collection

        out["ResourceCollection"] = (
            capo_devops_guru.types.resource_collection._serialize_json(
                value["resource_collection"]
            )
        )
    return out
