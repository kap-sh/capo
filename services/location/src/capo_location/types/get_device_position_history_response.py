"""Generated from Smithy shape ``com.amazonaws.location#GetDevicePositionHistoryResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_location.types.device_position_list
    import capo_location.types.token


class GetDevicePositionHistoryResponse(TypedDict, closed=True):
    device_positions: "capo_location.types.device_position_list.DevicePositionList"
    """<p>Contains the position history details for the requested device.</p>"""
    next_token: NotRequired["capo_location.types.token.Token"]
    """<p>A pagination token indicating there are additional pages available. You can use the token in a following request to fetch the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDevicePositionHistoryResponse:
    out: GetDevicePositionHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("DevicePositions") is not None:
        import capo_location.types.device_position_list

        out["device_positions"] = (
            capo_location.types.device_position_list._deserialize_json(
                data["DevicePositions"]
            )
        )
    else:
        out["device_positions"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: GetDevicePositionHistoryResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "device_positions" in value:
        import capo_location.types.device_position_list

        out["device_positions"] = (
            capo_location.types.device_position_list._redact_sensitive(
                value["device_positions"]
            )
        )
    return out
