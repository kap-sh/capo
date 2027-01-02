"""Generated from Smithy shape ``com.amazonaws.managedblockchain#NetworkEthereumAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.string


class NetworkEthereumAttributes(TypedDict, closed=True):
    chain_id: NotRequired["capo_managedblockchain.types.string.String"]
    """<p>The Ethereum <code>CHAIN_ID</code> associated with the Ethereum network. Chain IDs are as follows:</p> <ul> <li> <p>mainnet = <code>1</code> </p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkEthereumAttributes:
    out: NetworkEthereumAttributes = {}  # type: ignore[typeddict-item]
    if data.get("ChainId") is not None:
        out["chain_id"] = data["ChainId"]
    return out
