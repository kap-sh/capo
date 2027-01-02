"""Generated from Smithy shape ``com.amazonaws.iotwireless#UpdateWirelessGatewayTaskCreate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.lo_ra_wan_update_gateway_task_create
    import capo_iot_wireless.types.update_data_source


class UpdateWirelessGatewayTaskCreate(TypedDict, closed=True):
    update_data_source: NotRequired[
        "capo_iot_wireless.types.update_data_source.UpdateDataSource"
    ]
    """<p>The link to the S3 bucket.</p>"""
    update_data_role: NotRequired[
        "capo_iot_wireless.types.update_data_source.UpdateDataSource"
    ]
    """<p>The IAM role used to read data from the S3 bucket.</p>"""
    lo_ra_wan: NotRequired[
        "capo_iot_wireless.types.lo_ra_wan_update_gateway_task_create.LoRaWANUpdateGatewayTaskCreate"
    ]
    """<p>The properties that relate to the LoRaWAN wireless gateway.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateWirelessGatewayTaskCreate) -> dict:
    out: dict = {}
    if "update_data_source" in value:
        out["UpdateDataSource"] = value["update_data_source"]
    if "update_data_role" in value:
        out["UpdateDataRole"] = value["update_data_role"]
    if "lo_ra_wan" in value:
        import capo_iot_wireless.types.lo_ra_wan_update_gateway_task_create

        out["LoRaWAN"] = (
            capo_iot_wireless.types.lo_ra_wan_update_gateway_task_create._serialize_json(
                value["lo_ra_wan"]
            )
        )
    return out


def _deserialize_json(data: dict) -> UpdateWirelessGatewayTaskCreate:
    out: UpdateWirelessGatewayTaskCreate = {}  # type: ignore[typeddict-item]
    if data.get("UpdateDataSource") is not None:
        out["update_data_source"] = data["UpdateDataSource"]
    if data.get("UpdateDataRole") is not None:
        out["update_data_role"] = data["UpdateDataRole"]
    if data.get("LoRaWAN") is not None:
        import capo_iot_wireless.types.lo_ra_wan_update_gateway_task_create

        out["lo_ra_wan"] = (
            capo_iot_wireless.types.lo_ra_wan_update_gateway_task_create._deserialize_json(
                data["LoRaWAN"]
            )
        )
    return out
