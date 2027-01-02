"""Generated from Smithy shape ``com.amazonaws.iotwireless#ListPositionConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.next_token
    import capo_iot_wireless.types.position_configuration_list


class ListPositionConfigurationsResponse(TypedDict, closed=True):
    position_configuration_list: NotRequired[
        "capo_iot_wireless.types.position_configuration_list.PositionConfigurationList"
    ]
    """<p>A list of position configurations.</p>"""
    next_token: NotRequired["capo_iot_wireless.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <b>null</b> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPositionConfigurationsResponse:
    out: ListPositionConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PositionConfigurationList") is not None:
        import capo_iot_wireless.types.position_configuration_list

        out["position_configuration_list"] = (
            capo_iot_wireless.types.position_configuration_list._deserialize_json(
                data["PositionConfigurationList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
