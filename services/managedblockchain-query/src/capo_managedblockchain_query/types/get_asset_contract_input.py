"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#GetAssetContractInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.contract_identifier


class GetAssetContractInput(TypedDict, closed=True):
    contract_identifier: (
        "capo_managedblockchain_query.types.contract_identifier.ContractIdentifier"
    )
    """<p>Contains the blockchain address and network information about the contract.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAssetContractInput) -> dict:
    out: dict = {}
    import capo_managedblockchain_query.types.contract_identifier

    out["contractIdentifier"] = (
        capo_managedblockchain_query.types.contract_identifier._serialize_json(
            value["contract_identifier"]
        )
    )
    return out
