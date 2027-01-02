"""Generated from Smithy shape ``com.amazonaws.lambdacore#ListNetworkConnectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda_core.types.aws_gir_api_string
    import capo_lambda_core.types.network_connectors_list


class ListNetworkConnectorsResponse(TypedDict, closed=True):
    network_connectors: (
        "capo_lambda_core.types.network_connectors_list.NetworkConnectorsList"
    )
    """<p>A list of network connector summaries for the current page of results.</p>"""
    next_marker: NotRequired[
        "capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"
    ]
    """<p>The pagination token to include in a subsequent request to retrieve the next page. This value is null when there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNetworkConnectorsResponse:
    out: ListNetworkConnectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NetworkConnectors") is not None:
        import capo_lambda_core.types.network_connectors_list

        out["network_connectors"] = (
            capo_lambda_core.types.network_connectors_list._deserialize_json(
                data["NetworkConnectors"]
            )
        )
    else:
        out["network_connectors"] = []
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    return out
