"""Generated from Smithy shape ``com.amazonaws.managedblockchain#ListAccessorsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.accessor_list_max_results
    import capo_managedblockchain.types.accessor_network_type
    import capo_managedblockchain.types.pagination_token


class ListAccessorsInput(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_managedblockchain.types.accessor_list_max_results.AccessorListMaxResults"
    ]
    """<p> The maximum number of accessors to list.</p>"""
    next_token: NotRequired[
        "capo_managedblockchain.types.pagination_token.PaginationToken"
    ]
    """<p> The pagination token that indicates the next set of results to retrieve. </p>"""
    network_type: NotRequired[
        "capo_managedblockchain.types.accessor_network_type.AccessorNetworkType"
    ]
    """<p>The blockchain network that the <code>Accessor</code> token is created for.</p> <note> <p>Use the value <code>ETHEREUM_MAINNET_AND_GOERLI</code> for all existing <code>Accessors</code> tokens that were created before the <code>networkType</code> property was introduced.</p> </note>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAccessorsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAccessorsInput:
    out: ListAccessorsInput = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("NetworkType") is not None:
        import capo_managedblockchain.types.accessor_network_type

        out["network_type"] = (
            capo_managedblockchain.types.accessor_network_type.deserialize_json(
                data["NetworkType"]
            )
        )
    return out
