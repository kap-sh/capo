"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ListDestinationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.destination_list_definition
    import capo_iot_managed_integrations.types.next_token


class ListDestinationsResponse(TypedDict, closed=True):
    destination_list: NotRequired[
        "capo_iot_managed_integrations.types.destination_list_definition.DestinationListDefinition"
    ]
    """<p>The list of destinations.</p>"""
    next_token: NotRequired["capo_iot_managed_integrations.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDestinationsResponse:
    out: ListDestinationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DestinationList") is not None:
        import capo_iot_managed_integrations.types.destination_list_definition

        out["destination_list"] = (
            capo_iot_managed_integrations.types.destination_list_definition._deserialize_json(
                data["DestinationList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
