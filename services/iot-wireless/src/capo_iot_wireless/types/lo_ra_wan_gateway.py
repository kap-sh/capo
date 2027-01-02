"""Generated from Smithy shape ``com.amazonaws.iotwireless#LoRaWANGateway``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.beaconing
    import capo_iot_wireless.types.gateway_eui
    import capo_iot_wireless.types.gateway_max_eirp
    import capo_iot_wireless.types.join_eui_filters
    import capo_iot_wireless.types.net_id_filters
    import capo_iot_wireless.types.rf_region
    import capo_iot_wireless.types.sub_bands


class LoRaWANGateway(TypedDict, closed=True):
    gateway_eui: NotRequired["capo_iot_wireless.types.gateway_eui.GatewayEui"]
    """<p>The gateway's EUI value.</p>"""
    rf_region: NotRequired["capo_iot_wireless.types.rf_region.RfRegion"]
    """<p>The frequency band (RFRegion) value.</p>"""
    join_eui_filters: NotRequired[
        "capo_iot_wireless.types.join_eui_filters.JoinEuiFilters"
    ]
    net_id_filters: NotRequired["capo_iot_wireless.types.net_id_filters.NetIdFilters"]
    sub_bands: NotRequired["capo_iot_wireless.types.sub_bands.SubBands"]
    beaconing: NotRequired["capo_iot_wireless.types.beaconing.Beaconing"]
    """<p>Beaconing object information, which consists of the data rate and frequency parameters.</p>"""
    max_eirp: NotRequired["capo_iot_wireless.types.gateway_max_eirp.GatewayMaxEirp"]
    """<p>The MaxEIRP value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LoRaWANGateway) -> dict:
    out: dict = {}
    if "gateway_eui" in value:
        out["GatewayEui"] = value["gateway_eui"]
    if "rf_region" in value:
        out["RfRegion"] = value["rf_region"]
    if "join_eui_filters" in value:
        import capo_iot_wireless.types.join_eui_filters

        out["JoinEuiFilters"] = (
            capo_iot_wireless.types.join_eui_filters._serialize_json(
                value["join_eui_filters"]
            )
        )
    if "net_id_filters" in value:
        import capo_iot_wireless.types.net_id_filters

        out["NetIdFilters"] = capo_iot_wireless.types.net_id_filters._serialize_json(
            value["net_id_filters"]
        )
    if "sub_bands" in value:
        import capo_iot_wireless.types.sub_bands

        out["SubBands"] = capo_iot_wireless.types.sub_bands._serialize_json(
            value["sub_bands"]
        )
    if "beaconing" in value:
        import capo_iot_wireless.types.beaconing

        out["Beaconing"] = capo_iot_wireless.types.beaconing._serialize_json(
            value["beaconing"]
        )
    if "max_eirp" in value:
        out["MaxEirp"] = (
            "NaN"
            if value["max_eirp"] != value["max_eirp"]
            else "Infinity"
            if value["max_eirp"] == float("inf")
            else "-Infinity"
            if value["max_eirp"] == float("-inf")
            else value["max_eirp"]
        )
    return out


def _deserialize_json(data: dict) -> LoRaWANGateway:
    out: LoRaWANGateway = {}  # type: ignore[typeddict-item]
    if data.get("GatewayEui") is not None:
        out["gateway_eui"] = data["GatewayEui"]
    if data.get("RfRegion") is not None:
        out["rf_region"] = data["RfRegion"]
    if data.get("JoinEuiFilters") is not None:
        import capo_iot_wireless.types.join_eui_filters

        out["join_eui_filters"] = (
            capo_iot_wireless.types.join_eui_filters._deserialize_json(
                data["JoinEuiFilters"]
            )
        )
    if data.get("NetIdFilters") is not None:
        import capo_iot_wireless.types.net_id_filters

        out["net_id_filters"] = (
            capo_iot_wireless.types.net_id_filters._deserialize_json(
                data["NetIdFilters"]
            )
        )
    if data.get("SubBands") is not None:
        import capo_iot_wireless.types.sub_bands

        out["sub_bands"] = capo_iot_wireless.types.sub_bands._deserialize_json(
            data["SubBands"]
        )
    if data.get("Beaconing") is not None:
        import capo_iot_wireless.types.beaconing

        out["beaconing"] = capo_iot_wireless.types.beaconing._deserialize_json(
            data["Beaconing"]
        )
    if data.get("MaxEirp") is not None:
        out["max_eirp"] = float(data["MaxEirp"])
    return out
