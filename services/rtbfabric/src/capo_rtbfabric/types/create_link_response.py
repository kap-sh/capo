"""Generated from Smithy shape ``com.amazonaws.rtbfabric#CreateLinkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_rtbfabric.types.connectivity_type
    import capo_rtbfabric.types.error_details
    import capo_rtbfabric.types.gateway_id
    import capo_rtbfabric.types.link_attributes
    import capo_rtbfabric.types.link_direction
    import capo_rtbfabric.types.link_id
    import capo_rtbfabric.types.link_log_settings
    import capo_rtbfabric.types.link_status
    import capo_rtbfabric.types.module_configuration_list


class CreateLinkResponse(TypedDict, closed=True):
    gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId"
    """<p>The unique identifier of the gateway.</p>"""
    peer_gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId"
    """<p>The unique identifier of the peer gateway.</p>"""
    status: "capo_rtbfabric.types.link_status.LinkStatus"
    """<p>The status of the request.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp of when the link was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The timestamp of when the link was updated.</p>"""
    direction: NotRequired["capo_rtbfabric.types.link_direction.LinkDirection"]
    """<p>The direction of the link.</p>"""
    flow_modules: NotRequired[
        "capo_rtbfabric.types.module_configuration_list.ModuleConfigurationList"
    ]
    """<p>The configuration of flow modules.</p>"""
    pending_flow_modules: NotRequired[
        "capo_rtbfabric.types.module_configuration_list.ModuleConfigurationList"
    ]
    """<p>The configuration of pending flow modules.</p>"""
    attributes: NotRequired["capo_rtbfabric.types.link_attributes.LinkAttributes"]
    """<p>Attributes of the link.</p>"""
    log_settings: NotRequired["capo_rtbfabric.types.link_log_settings.LinkLogSettings"]
    connectivity_type: NotRequired[
        "capo_rtbfabric.types.connectivity_type.ConnectivityType"
    ]
    """<p>The connectivity type of the link.</p>"""
    error_details: NotRequired["capo_rtbfabric.types.error_details.ErrorDetails"]
    """<p>The causes of the failure, such as a deleted subnet. Present only when the resource has failed.</p>"""
    link_id: "capo_rtbfabric.types.link_id.LinkId"
    """<p>The unique identifier of the link.</p>"""
    customer_provided_id: NotRequired["str"]
    """<p>The customer-provided unique identifier of the link.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateLinkResponse:
    out: CreateLinkResponse = {}  # type: ignore[typeddict-item]
    if data.get("gatewayId") is not None:
        out["gateway_id"] = data["gatewayId"]
    else:
        out["gateway_id"] = ""
    if data.get("peerGatewayId") is not None:
        out["peer_gateway_id"] = data["peerGatewayId"]
    else:
        out["peer_gateway_id"] = ""
    if data.get("status") is not None:
        import capo_rtbfabric.types.link_status

        out["status"] = capo_rtbfabric.types.link_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast("capo_rtbfabric.types.link_status.LinkStatus", "")
    if data.get("createdAt") is not None:
        import capo_rtbfabric.types._prelude.timestamp

        out["created_at"] = capo_rtbfabric.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_rtbfabric.types._prelude.timestamp

        out["updated_at"] = capo_rtbfabric.types._prelude.timestamp._deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("direction") is not None:
        import capo_rtbfabric.types.link_direction

        out["direction"] = capo_rtbfabric.types.link_direction._deserialize_json(
            data["direction"]
        )
    if data.get("flowModules") is not None:
        import capo_rtbfabric.types.module_configuration_list

        out["flow_modules"] = (
            capo_rtbfabric.types.module_configuration_list._deserialize_json(
                data["flowModules"]
            )
        )
    if data.get("pendingFlowModules") is not None:
        import capo_rtbfabric.types.module_configuration_list

        out["pending_flow_modules"] = (
            capo_rtbfabric.types.module_configuration_list._deserialize_json(
                data["pendingFlowModules"]
            )
        )
    if data.get("attributes") is not None:
        import capo_rtbfabric.types.link_attributes

        out["attributes"] = capo_rtbfabric.types.link_attributes._deserialize_json(
            data["attributes"]
        )
    if data.get("logSettings") is not None:
        import capo_rtbfabric.types.link_log_settings

        out["log_settings"] = capo_rtbfabric.types.link_log_settings._deserialize_json(
            data["logSettings"]
        )
    if data.get("connectivityType") is not None:
        import capo_rtbfabric.types.connectivity_type

        out["connectivity_type"] = (
            capo_rtbfabric.types.connectivity_type._deserialize_json(
                data["connectivityType"]
            )
        )
    if data.get("errorDetails") is not None:
        import capo_rtbfabric.types.error_details

        out["error_details"] = capo_rtbfabric.types.error_details._deserialize_json(
            data["errorDetails"]
        )
    if data.get("linkId") is not None:
        out["link_id"] = data["linkId"]
    else:
        out["link_id"] = ""
    if data.get("customerProvidedId") is not None:
        out["customer_provided_id"] = data["customerProvidedId"]
    return out
