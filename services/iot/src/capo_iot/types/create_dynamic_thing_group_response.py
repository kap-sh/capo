"""Generated from Smithy shape ``com.amazonaws.iot#CreateDynamicThingGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.index_name
    import capo_iot.types.query_string
    import capo_iot.types.query_version
    import capo_iot.types.thing_group_arn
    import capo_iot.types.thing_group_id
    import capo_iot.types.thing_group_name


class CreateDynamicThingGroupResponse(TypedDict, closed=True):
    thing_group_name: NotRequired["capo_iot.types.thing_group_name.ThingGroupName"]
    """<p>The dynamic thing group name.</p>"""
    thing_group_arn: NotRequired["capo_iot.types.thing_group_arn.ThingGroupArn"]
    """<p>The dynamic thing group ARN.</p>"""
    thing_group_id: NotRequired["capo_iot.types.thing_group_id.ThingGroupId"]
    """<p>The dynamic thing group ID.</p>"""
    index_name: NotRequired["capo_iot.types.index_name.IndexName"]
    """<p>The dynamic thing group index name.</p>"""
    query_string: NotRequired["capo_iot.types.query_string.QueryString"]
    """<p>The dynamic thing group search query string.</p>"""
    query_version: NotRequired["capo_iot.types.query_version.QueryVersion"]
    """<p>The dynamic thing group query version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDynamicThingGroupResponse:
    out: CreateDynamicThingGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("thingGroupName") is not None:
        out["thing_group_name"] = data["thingGroupName"]
    if data.get("thingGroupArn") is not None:
        out["thing_group_arn"] = data["thingGroupArn"]
    if data.get("thingGroupId") is not None:
        out["thing_group_id"] = data["thingGroupId"]
    if data.get("indexName") is not None:
        out["index_name"] = data["indexName"]
    if data.get("queryString") is not None:
        out["query_string"] = data["queryString"]
    if data.get("queryVersion") is not None:
        out["query_version"] = data["queryVersion"]
    return out
