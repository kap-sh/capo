"""Generated from Smithy shape ``com.amazonaws.iotwireless#LoRaWANPublicGatewayMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.dl_allowed
    import capo_iot_wireless.types.double
    import capo_iot_wireless.types.id
    import capo_iot_wireless.types.provider_net_id
    import capo_iot_wireless.types.rf_region


class LoRaWANPublicGatewayMetadata(TypedDict, closed=True):
    provider_net_id: NotRequired[
        "capo_iot_wireless.types.provider_net_id.ProviderNetId"
    ]
    """<p>The ID of the LoRaWAN public network provider.</p>"""
    id: NotRequired["capo_iot_wireless.types.id.Id"]
    """<p>The ID of the gateways that are operated by the network provider.</p>"""
    rssi: NotRequired["capo_iot_wireless.types.double.Double"]
    """<p>The RSSI (received signal strength indicator) value.</p>"""
    snr: NotRequired["capo_iot_wireless.types.double.Double"]
    """<p>The SNR (signal to noise ratio) value.</p>"""
    rf_region: NotRequired["capo_iot_wireless.types.rf_region.RfRegion"]
    dl_allowed: NotRequired["capo_iot_wireless.types.dl_allowed.DlAllowed"]
    """<p>Boolean that indicates whether downlink is allowed using the network.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LoRaWANPublicGatewayMetadata:
    out: LoRaWANPublicGatewayMetadata = {}  # type: ignore[typeddict-item]
    if data.get("ProviderNetId") is not None:
        out["provider_net_id"] = data["ProviderNetId"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Rssi") is not None:
        out["rssi"] = float(data["Rssi"])
    if data.get("Snr") is not None:
        out["snr"] = float(data["Snr"])
    if data.get("RfRegion") is not None:
        out["rf_region"] = data["RfRegion"]
    if data.get("DlAllowed") is not None:
        out["dl_allowed"] = data["DlAllowed"]
    return out
