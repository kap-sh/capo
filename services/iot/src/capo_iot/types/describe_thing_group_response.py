"""Generated from Smithy shape ``com.amazonaws.iot#DescribeThingGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.dynamic_group_status
    import capo_iot.types.index_name
    import capo_iot.types.query_string
    import capo_iot.types.query_version
    import capo_iot.types.thing_group_arn
    import capo_iot.types.thing_group_id
    import capo_iot.types.thing_group_metadata
    import capo_iot.types.thing_group_name
    import capo_iot.types.thing_group_properties
    import capo_iot.types.version


class DescribeThingGroupResponse(TypedDict, closed=True):
    thing_group_name: NotRequired["capo_iot.types.thing_group_name.ThingGroupName"]
    """<p>The name of the thing group.</p>"""
    thing_group_id: NotRequired["capo_iot.types.thing_group_id.ThingGroupId"]
    """<p>The thing group ID.</p>"""
    thing_group_arn: NotRequired["capo_iot.types.thing_group_arn.ThingGroupArn"]
    """<p>The thing group ARN.</p>"""
    version: "capo_iot.types.version.Version"
    """<p>The version of the thing group.</p>"""
    thing_group_properties: NotRequired[
        "capo_iot.types.thing_group_properties.ThingGroupProperties"
    ]
    """<p>The thing group properties.</p>"""
    thing_group_metadata: NotRequired[
        "capo_iot.types.thing_group_metadata.ThingGroupMetadata"
    ]
    """<p>Thing group metadata.</p>"""
    index_name: NotRequired["capo_iot.types.index_name.IndexName"]
    """<p>The dynamic thing group index name.</p>"""
    query_string: NotRequired["capo_iot.types.query_string.QueryString"]
    """<p>The dynamic thing group search query string.</p>"""
    query_version: NotRequired["capo_iot.types.query_version.QueryVersion"]
    """<p>The dynamic thing group query version.</p>"""
    status: NotRequired["capo_iot.types.dynamic_group_status.DynamicGroupStatus"]
    """<p>The dynamic thing group status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeThingGroupResponse:
    out: DescribeThingGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("thingGroupName") is not None:
        out["thing_group_name"] = data["thingGroupName"]
    if data.get("thingGroupId") is not None:
        out["thing_group_id"] = data["thingGroupId"]
    if data.get("thingGroupArn") is not None:
        out["thing_group_arn"] = data["thingGroupArn"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    if data.get("thingGroupProperties") is not None:
        import capo_iot.types.thing_group_properties

        out["thing_group_properties"] = (
            capo_iot.types.thing_group_properties._deserialize_json(
                data["thingGroupProperties"]
            )
        )
    if data.get("thingGroupMetadata") is not None:
        import capo_iot.types.thing_group_metadata

        out["thing_group_metadata"] = (
            capo_iot.types.thing_group_metadata._deserialize_json(
                data["thingGroupMetadata"]
            )
        )
    if data.get("indexName") is not None:
        out["index_name"] = data["indexName"]
    if data.get("queryString") is not None:
        out["query_string"] = data["queryString"]
    if data.get("queryVersion") is not None:
        out["query_version"] = data["queryVersion"]
    if data.get("status") is not None:
        import capo_iot.types.dynamic_group_status

        out["status"] = capo_iot.types.dynamic_group_status._deserialize_json(
            data["status"]
        )
    return out
