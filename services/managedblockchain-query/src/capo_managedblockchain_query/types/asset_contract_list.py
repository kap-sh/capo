"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#AssetContractList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.asset_contract

AssetContractList: TypeAlias = list[
    "capo_managedblockchain_query.types.asset_contract.AssetContract"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetContractList:
    import capo_managedblockchain_query.types.asset_contract

    out: AssetContractList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_managedblockchain_query.types.asset_contract._deserialize_json(item)
        )
    return out
