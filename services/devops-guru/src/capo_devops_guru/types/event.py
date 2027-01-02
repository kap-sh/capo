"""Generated from Smithy shape ``com.amazonaws.devopsguru#Event``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.event_class
    import capo_devops_guru.types.event_data_source
    import capo_devops_guru.types.event_id
    import capo_devops_guru.types.event_name
    import capo_devops_guru.types.event_resources
    import capo_devops_guru.types.event_source
    import capo_devops_guru.types.resource_collection
    import capo_devops_guru.types.timestamp


class Event(TypedDict, closed=True):
    resource_collection: NotRequired[
        "capo_devops_guru.types.resource_collection.ResourceCollection"
    ]
    id: NotRequired["capo_devops_guru.types.event_id.EventId"]
    """<p> The ID of the event. </p>"""
    time: NotRequired["capo_devops_guru.types.timestamp.Timestamp"]
    """<p> A <code>Timestamp</code> that specifies the time the event occurred. </p>"""
    event_source: NotRequired["capo_devops_guru.types.event_source.EventSource"]
    """<p> The Amazon Web Services source that emitted the event. </p>"""
    name: NotRequired["capo_devops_guru.types.event_name.EventName"]
    """<p> The name of the event. </p>"""
    data_source: NotRequired["capo_devops_guru.types.event_data_source.EventDataSource"]
    """<p> The source, <code>AWS_CLOUD_TRAIL</code> or <code>AWS_CODE_DEPLOY</code>, where DevOps Guru analysis found the event. </p>"""
    event_class: NotRequired["capo_devops_guru.types.event_class.EventClass"]
    """<p> The class of the event. The class specifies what the event is related to, such as an infrastructure change, a deployment, or a schema change. </p>"""
    resources: NotRequired["capo_devops_guru.types.event_resources.EventResources"]
    """<p> An <code>EventResource</code> object that contains information about the resource that emitted the event. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Event:
    out: Event = {}  # type: ignore[typeddict-item]
    if data.get("ResourceCollection") is not None:
        import capo_devops_guru.types.resource_collection

        out["resource_collection"] = (
            capo_devops_guru.types.resource_collection._deserialize_json(
                data["ResourceCollection"]
            )
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Time") is not None:
        import capo_devops_guru.types.timestamp

        out["time"] = capo_devops_guru.types.timestamp._deserialize_json(data["Time"])
    if data.get("EventSource") is not None:
        out["event_source"] = data["EventSource"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("DataSource") is not None:
        import capo_devops_guru.types.event_data_source

        out["data_source"] = capo_devops_guru.types.event_data_source._deserialize_json(
            data["DataSource"]
        )
    if data.get("EventClass") is not None:
        import capo_devops_guru.types.event_class

        out["event_class"] = capo_devops_guru.types.event_class._deserialize_json(
            data["EventClass"]
        )
    if data.get("Resources") is not None:
        import capo_devops_guru.types.event_resources

        out["resources"] = capo_devops_guru.types.event_resources._deserialize_json(
            data["Resources"]
        )
    return out
