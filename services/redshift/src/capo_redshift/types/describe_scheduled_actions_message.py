"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeScheduledActionsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.boolean_optional
    import capo_redshift.types.integer_optional
    import capo_redshift.types.scheduled_action_filter_list
    import capo_redshift.types.scheduled_action_type_values
    import capo_redshift.types.string
    import capo_redshift.types.t_stamp


class DescribeScheduledActionsMessage(TypedDict, closed=True):
    scheduled_action_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the scheduled action to retrieve. </p>"""
    target_action_type: NotRequired[
        "capo_redshift.types.scheduled_action_type_values.ScheduledActionTypeValues"
    ]
    """<p>The type of the scheduled actions to retrieve. </p>"""
    start_time: NotRequired["capo_redshift.types.t_stamp.TStamp"]
    """<p>The start time in UTC of the scheduled actions to retrieve. Only active scheduled actions that have invocations after this time are retrieved.</p>"""
    end_time: NotRequired["capo_redshift.types.t_stamp.TStamp"]
    """<p>The end time in UTC of the scheduled action to retrieve. Only active scheduled actions that have invocations before this time are retrieved.</p>"""
    active: NotRequired["capo_redshift.types.boolean_optional.BooleanOptional"]
    """<p>If true, retrieve only active scheduled actions. If false, retrieve only disabled scheduled actions. </p>"""
    filters: NotRequired[
        "capo_redshift.types.scheduled_action_filter_list.ScheduledActionFilterList"
    ]
    """<p>List of scheduled action filters. </p>"""
    marker: NotRequired["capo_redshift.types.string.String"]
    """<p>An optional parameter that specifies the starting point to return a set of response records. When the results of a <a>DescribeScheduledActions</a> request exceed the value specified in <code>MaxRecords</code>, Amazon Web Services returns a value in the <code>Marker</code> field of the response. You can retrieve the next set of response records by providing the returned marker value in the <code>Marker</code> parameter and retrying the request. </p>"""
    max_records: NotRequired["capo_redshift.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified <code>MaxRecords</code> value, a value is returned in a <code>marker</code> field of the response. You can retrieve the next set of records by retrying the command with the returned marker value. </p> <p>Default: <code>100</code> </p> <p>Constraints: minimum 20, maximum 100.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeScheduledActionsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "scheduled_action_name" in value:
        pairs.append(
            (f"{key_prefix}ScheduledActionName", str(value["scheduled_action_name"]))
        )
    if "target_action_type" in value:
        import capo_redshift.types.scheduled_action_type_values

        capo_redshift.types.scheduled_action_type_values._serialize_query(
            value["target_action_type"], pairs, f"{key_prefix}TargetActionType"
        )
    if "start_time" in value:
        import capo_redshift.types.t_stamp

        capo_redshift.types.t_stamp._serialize_query(
            value["start_time"], pairs, f"{key_prefix}StartTime"
        )
    if "end_time" in value:
        import capo_redshift.types.t_stamp

        capo_redshift.types.t_stamp._serialize_query(
            value["end_time"], pairs, f"{key_prefix}EndTime"
        )
    if "active" in value:
        pairs.append((f"{key_prefix}Active", "true" if value["active"] else "false"))
    if "filters" in value:
        import capo_redshift.types.scheduled_action_filter_list

        capo_redshift.types.scheduled_action_filter_list._serialize_query(
            value["filters"], pairs, f"{key_prefix}Filters"
        )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
