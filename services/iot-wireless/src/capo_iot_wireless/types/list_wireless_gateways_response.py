"""Generated from Smithy shape ``com.amazonaws.iotwireless#ListWirelessGatewaysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.next_token
    import capo_iot_wireless.types.wireless_gateway_statistics_list


class ListWirelessGatewaysResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_iot_wireless.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <b>null</b> if there are no additional results.</p>"""
    wireless_gateway_list: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_statistics_list.WirelessGatewayStatisticsList"
    ]
    """<p>The ID of the wireless gateway.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWirelessGatewaysResponse:
    out: ListWirelessGatewaysResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("WirelessGatewayList") is not None:
        import capo_iot_wireless.types.wireless_gateway_statistics_list

        out["wireless_gateway_list"] = (
            capo_iot_wireless.types.wireless_gateway_statistics_list._deserialize_json(
                data["WirelessGatewayList"]
            )
        )
    return out
