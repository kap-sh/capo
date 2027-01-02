"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetServiceEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.certificate_pem
    import capo_iot_wireless.types.end_point
    import capo_iot_wireless.types.wireless_gateway_service_type


class GetServiceEndpointResponse(TypedDict, closed=True):
    service_type: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_service_type.WirelessGatewayServiceType"
    ]
    """<p>The endpoint's service type.</p>"""
    service_endpoint: NotRequired["capo_iot_wireless.types.end_point.EndPoint"]
    """<p>The service endpoint value.</p>"""
    server_trust: NotRequired["capo_iot_wireless.types.certificate_pem.CertificatePEM"]
    """<p>The Root CA of the server trust certificate.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetServiceEndpointResponse:
    out: GetServiceEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("ServiceType") is not None:
        import capo_iot_wireless.types.wireless_gateway_service_type

        out["service_type"] = (
            capo_iot_wireless.types.wireless_gateway_service_type._deserialize_json(
                data["ServiceType"]
            )
        )
    if data.get("ServiceEndpoint") is not None:
        out["service_endpoint"] = data["ServiceEndpoint"]
    if data.get("ServerTrust") is not None:
        out["server_trust"] = data["ServerTrust"]
    return out
