"""Generated from Smithy shape ``com.amazonaws.redshift#SnapshotSchedule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.associated_cluster_list
    import capo_redshift.types.integer_optional
    import capo_redshift.types.schedule_definition_list
    import capo_redshift.types.scheduled_snapshot_time_list
    import capo_redshift.types.string
    import capo_redshift.types.tag_list


class SnapshotSchedule(TypedDict, closed=True):
    schedule_definitions: NotRequired[
        "capo_redshift.types.schedule_definition_list.ScheduleDefinitionList"
    ]
    """<p>A list of ScheduleDefinitions.</p>"""
    schedule_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>A unique identifier for the schedule.</p>"""
    schedule_description: NotRequired["capo_redshift.types.string.String"]
    """<p>The description of the schedule.</p>"""
    tags: NotRequired["capo_redshift.types.tag_list.TagList"]
    """<p>An optional set of tags describing the schedule.</p>"""
    next_invocations: NotRequired[
        "capo_redshift.types.scheduled_snapshot_time_list.ScheduledSnapshotTimeList"
    ]
    """<p></p>"""
    associated_cluster_count: NotRequired[
        "capo_redshift.types.integer_optional.IntegerOptional"
    ]
    """<p>The number of clusters associated with the schedule.</p>"""
    associated_clusters: NotRequired[
        "capo_redshift.types.associated_cluster_list.AssociatedClusterList"
    ]
    """<p>A list of clusters associated with the schedule. A maximum of 100 clusters is returned.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SnapshotSchedule:
    out: SnapshotSchedule = {}  # type: ignore[typeddict-item]
    child_schedule_definitions = el.find("ScheduleDefinitions")
    if child_schedule_definitions is not None:
        import capo_redshift.types.schedule_definition_list

        out["schedule_definitions"] = (
            capo_redshift.types.schedule_definition_list._deserialize_query(
                child_schedule_definitions
            )
        )
    child_schedule_identifier = el.find("ScheduleIdentifier")
    if child_schedule_identifier is not None:
        out["schedule_identifier"] = str(child_schedule_identifier.text or "")
    child_schedule_description = el.find("ScheduleDescription")
    if child_schedule_description is not None:
        out["schedule_description"] = str(child_schedule_description.text or "")
    child_tags = el.find("Tags")
    if child_tags is not None:
        import capo_redshift.types.tag_list

        out["tags"] = capo_redshift.types.tag_list._deserialize_query(child_tags)
    child_next_invocations = el.find("NextInvocations")
    if child_next_invocations is not None:
        import capo_redshift.types.scheduled_snapshot_time_list

        out["next_invocations"] = (
            capo_redshift.types.scheduled_snapshot_time_list._deserialize_query(
                child_next_invocations
            )
        )
    child_associated_cluster_count = el.find("AssociatedClusterCount")
    if child_associated_cluster_count is not None:
        out["associated_cluster_count"] = int(child_associated_cluster_count.text or "")
    child_associated_clusters = el.find("AssociatedClusters")
    if child_associated_clusters is not None:
        import capo_redshift.types.associated_cluster_list

        out["associated_clusters"] = (
            capo_redshift.types.associated_cluster_list._deserialize_query(
                child_associated_clusters
            )
        )
    return out
