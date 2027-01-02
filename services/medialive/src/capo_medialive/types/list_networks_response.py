"""Generated from Smithy shape ``com.amazonaws.medialive#ListNetworksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_describe_network_summary
    import capo_medialive.types.__string


class ListNetworksResponse(TypedDict, closed=True):
    networks: NotRequired[
        "capo_medialive.types.__list_of_describe_network_summary.__listOfDescribeNetworkSummary"
    ]
    """An array of networks that you have created."""
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """Token for the next ListNetworks request."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNetworksResponse:
    out: ListNetworksResponse = {}  # type: ignore[typeddict-item]
    if data.get("networks") is not None:
        import capo_medialive.types.__list_of_describe_network_summary

        out["networks"] = (
            capo_medialive.types.__list_of_describe_network_summary._deserialize_json(
                data["networks"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
