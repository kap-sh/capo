"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#TimeFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.blockchain_instant

TimeFilter = TypedDict(
    "TimeFilter",
    {
        "from": NotRequired[
            "capo_managedblockchain_query.types.blockchain_instant.BlockchainInstant"
        ],
        "to": NotRequired[
            "capo_managedblockchain_query.types.blockchain_instant.BlockchainInstant"
        ],
    },
    closed=True,
)


# --- restJson1 ser/de ---
def _serialize_json(value: TimeFilter) -> dict:
    out: dict = {}
    if "from" in value:
        import capo_managedblockchain_query.types.blockchain_instant

        out["from"] = (
            capo_managedblockchain_query.types.blockchain_instant._serialize_json(
                value["from"]
            )
        )
    if "to" in value:
        import capo_managedblockchain_query.types.blockchain_instant

        out["to"] = (
            capo_managedblockchain_query.types.blockchain_instant._serialize_json(
                value["to"]
            )
        )
    return out
