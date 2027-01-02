"""Generated from Smithy shape ``com.amazonaws.sesv2#GetMultiRegionEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.endpoint_id
    import capo_sesv2.types.endpoint_name
    import capo_sesv2.types.routes
    import capo_sesv2.types.status
    import capo_sesv2.types.timestamp


class GetMultiRegionEndpointResponse(TypedDict, closed=True):
    endpoint_name: NotRequired["capo_sesv2.types.endpoint_name.EndpointName"]
    """<p>The name of the multi-region endpoint (global-endpoint).</p>"""
    endpoint_id: NotRequired["capo_sesv2.types.endpoint_id.EndpointId"]
    """<p>The ID of the multi-region endpoint (global-endpoint).</p>"""
    routes: NotRequired["capo_sesv2.types.routes.Routes"]
    """<p>Contains routes information for the multi-region endpoint (global-endpoint).</p>"""
    status: NotRequired["capo_sesv2.types.status.Status"]
    """<p>The status of the multi-region endpoint (global-endpoint).</p> <ul> <li> <p> <code>CREATING</code> – The resource is being provisioned.</p> </li> <li> <p> <code>READY</code> – The resource is ready to use.</p> </li> <li> <p> <code>FAILED</code> – The resource failed to be provisioned.</p> </li> <li> <p> <code>DELETING</code> – The resource is being deleted as requested.</p> </li> </ul>"""
    created_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The time stamp of when the multi-region endpoint (global-endpoint) was created.</p>"""
    last_updated_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The time stamp of when the multi-region endpoint (global-endpoint) was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMultiRegionEndpointResponse:
    out: GetMultiRegionEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("EndpointName") is not None:
        out["endpoint_name"] = data["EndpointName"]
    if data.get("EndpointId") is not None:
        out["endpoint_id"] = data["EndpointId"]
    if data.get("Routes") is not None:
        import capo_sesv2.types.routes

        out["routes"] = capo_sesv2.types.routes._deserialize_json(data["Routes"])
    if data.get("Status") is not None:
        import capo_sesv2.types.status

        out["status"] = capo_sesv2.types.status._deserialize_json(data["Status"])
    if data.get("CreatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["created_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["CreatedTimestamp"]
        )
    if data.get("LastUpdatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["last_updated_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["LastUpdatedTimestamp"]
        )
    return out
