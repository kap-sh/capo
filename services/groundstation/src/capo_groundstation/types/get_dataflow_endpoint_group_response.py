"""Generated from Smithy shape ``com.amazonaws.groundstation#GetDataflowEndpointGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.dataflow_endpoint_group_arn
    import capo_groundstation.types.dataflow_endpoint_group_duration_in_seconds
    import capo_groundstation.types.endpoint_details_list
    import capo_groundstation.types.tags_map
    import capo_groundstation.types.uuid


class GetDataflowEndpointGroupResponse(TypedDict, closed=True):
    dataflow_endpoint_group_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>UUID of a dataflow endpoint group.</p>"""
    dataflow_endpoint_group_arn: NotRequired[
        "capo_groundstation.types.dataflow_endpoint_group_arn.DataflowEndpointGroupArn"
    ]
    """<p>ARN of a dataflow endpoint group.</p>"""
    endpoints_details: NotRequired[
        "capo_groundstation.types.endpoint_details_list.EndpointDetailsList"
    ]
    """<p>Details of a dataflow endpoint.</p>"""
    tags: NotRequired["capo_groundstation.types.tags_map.TagsMap"]
    """<p>Tags assigned to a dataflow endpoint group.</p>"""
    contact_pre_pass_duration_seconds: NotRequired[
        "capo_groundstation.types.dataflow_endpoint_group_duration_in_seconds.DataflowEndpointGroupDurationInSeconds"
    ]
    """<p>Amount of time, in seconds, before a contact starts that the Ground Station Dataflow Endpoint Group will be in a <code>PREPASS</code> state. A Ground Station Dataflow Endpoint Group State Change event will be emitted when the Dataflow Endpoint Group enters and exits the <code>PREPASS</code> state.</p>"""
    contact_post_pass_duration_seconds: NotRequired[
        "capo_groundstation.types.dataflow_endpoint_group_duration_in_seconds.DataflowEndpointGroupDurationInSeconds"
    ]
    """<p>Amount of time, in seconds, after a contact ends that the Ground Station Dataflow Endpoint Group will be in a <code>POSTPASS</code> state. A Ground Station Dataflow Endpoint Group State Change event will be emitted when the Dataflow Endpoint Group enters and exits the <code>POSTPASS</code> state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataflowEndpointGroupResponse:
    out: GetDataflowEndpointGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("dataflowEndpointGroupId") is not None:
        out["dataflow_endpoint_group_id"] = data["dataflowEndpointGroupId"]
    if data.get("dataflowEndpointGroupArn") is not None:
        out["dataflow_endpoint_group_arn"] = data["dataflowEndpointGroupArn"]
    if data.get("endpointsDetails") is not None:
        import capo_groundstation.types.endpoint_details_list

        out["endpoints_details"] = (
            capo_groundstation.types.endpoint_details_list._deserialize_json(
                data["endpointsDetails"]
            )
        )
    if data.get("tags") is not None:
        import capo_groundstation.types.tags_map

        out["tags"] = capo_groundstation.types.tags_map._deserialize_json(data["tags"])
    if data.get("contactPrePassDurationSeconds") is not None:
        out["contact_pre_pass_duration_seconds"] = data["contactPrePassDurationSeconds"]
    if data.get("contactPostPassDurationSeconds") is not None:
        out["contact_post_pass_duration_seconds"] = data[
            "contactPostPassDurationSeconds"
        ]
    return out
