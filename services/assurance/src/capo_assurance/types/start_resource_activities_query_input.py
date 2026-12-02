"""Generated from Smithy shape ``com.amazonaws.assurance#StartResourceActivitiesQueryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.activity_aggregation_level_list
    import capo_assurance.types.environment_arn
    import capo_assurance.types.project_name
    import capo_assurance.types.resource_activities_filter_list
    import capo_assurance.types.resource_arn


class StartResourceActivitiesQueryInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of the environment to query in.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The project to query in.</p>"""
    actor_arn: "capo_assurance.types.resource_arn.ResourceArn"
    """<p>The ARN of the agent runtime whose activity to query. The agent runtime must be in your AWS account.</p>"""
    start_time: NotRequired["datetime.datetime"]
    """<p>The start of the time range to query, inclusive. The default is 24 hours before the request.</p>"""
    end_time: NotRequired["datetime.datetime"]
    """<p>The end of the time range to query, exclusive. The default is the time of the request.</p>"""
    aggregation_levels: NotRequired[
        "capo_assurance.types.activity_aggregation_level_list.ActivityAggregationLevelList"
    ]
    """<p>The ways to group the results. By default, the results include every grouping. Valid values:</p> <ul> <li> <p> <code>ACTION</code> – Call counts for each AWS service and API action.</p> </li> <li> <p> <code>RESOURCE</code> – Call counts for each resource.</p> </li> <li> <p> <code>SESSION</code> – The agent sessions in the time range.</p> </li> </ul>"""
    filters: NotRequired[
        "capo_assurance.types.resource_activities_filter_list.ResourceActivitiesFilterList"
    ]
    """<p>The filters to apply to the results. A result must match every filter. Within one filter, a result must match at least one of the values. If you don't specify any filters, the query returns all activity in the time range.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StartResourceActivitiesQueryInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    out["actorArn"] = value["actor_arn"]
    if "start_time" in value:
        import capo_assurance.types._prelude.timestamp

        out["startTime"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_assurance.types._prelude.timestamp

        out["endTime"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["end_time"]
        )
    if "aggregation_levels" in value:
        import capo_assurance.types.activity_aggregation_level_list

        out["aggregationLevels"] = (
            capo_assurance.types.activity_aggregation_level_list.serialize_cbor(
                value["aggregation_levels"]
            )
        )
    if "filters" in value:
        import capo_assurance.types.resource_activities_filter_list

        out["filters"] = (
            capo_assurance.types.resource_activities_filter_list.serialize_cbor(
                value["filters"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> StartResourceActivitiesQueryInput:
    out: StartResourceActivitiesQueryInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("actorArn") is not None:
        out["actor_arn"] = data["actorArn"]
    else:
        out["actor_arn"] = ""
    if data.get("startTime") is not None:
        import capo_assurance.types._prelude.timestamp

        out["start_time"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_assurance.types._prelude.timestamp

        out["end_time"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["endTime"]
        )
    if data.get("aggregationLevels") is not None:
        import capo_assurance.types.activity_aggregation_level_list

        out["aggregation_levels"] = (
            capo_assurance.types.activity_aggregation_level_list.deserialize_cbor(
                data["aggregationLevels"]
            )
        )
    if data.get("filters") is not None:
        import capo_assurance.types.resource_activities_filter_list

        out["filters"] = (
            capo_assurance.types.resource_activities_filter_list.deserialize_cbor(
                data["filters"]
            )
        )
    return out
