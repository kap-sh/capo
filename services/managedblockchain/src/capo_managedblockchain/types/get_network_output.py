"""Generated from Smithy shape ``com.amazonaws.managedblockchain#GetNetworkOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.network


class GetNetworkOutput(TypedDict, closed=True):
    network: NotRequired["capo_managedblockchain.types.network.Network"]
    """<p>An object containing network configuration parameters.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetNetworkOutput:
    out: GetNetworkOutput = {}  # type: ignore[typeddict-item]
    if data.get("Network") is not None:
        import capo_managedblockchain.types.network

        out["network"] = capo_managedblockchain.types.network._deserialize_json(
            data["Network"]
        )
    return out
