"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#TokenFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.chain_address
    import capo_managedblockchain_query.types.query_network
    import capo_managedblockchain_query.types.query_token_id


class TokenFilter(TypedDict, closed=True):
    network: "capo_managedblockchain_query.types.query_network.QueryNetwork"
    """<p>The blockchain network of the token.</p>"""
    contract_address: NotRequired[
        "capo_managedblockchain_query.types.chain_address.ChainAddress"
    ]
    """<p>This is the address of the contract.</p>"""
    token_id: NotRequired[
        "capo_managedblockchain_query.types.query_token_id.QueryTokenId"
    ]
    """<p>The unique identifier of the token.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TokenFilter) -> dict:
    out: dict = {}
    out["network"] = value["network"]
    if "contract_address" in value:
        out["contractAddress"] = value["contract_address"]
    if "token_id" in value:
        out["tokenId"] = value["token_id"]
    return out
