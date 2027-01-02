"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#BatchGetTokenBalanceOutputItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_managedblockchain_query.errors import DeserializationError

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.blockchain_instant
    import capo_managedblockchain_query.types.owner_identifier
    import capo_managedblockchain_query.types.token_identifier


class BatchGetTokenBalanceOutputItem(TypedDict, closed=True):
    owner_identifier: NotRequired[
        "capo_managedblockchain_query.types.owner_identifier.OwnerIdentifier"
    ]
    token_identifier: NotRequired[
        "capo_managedblockchain_query.types.token_identifier.TokenIdentifier"
    ]
    balance: "str"
    """<p>The container for the token balance.</p>"""
    at_blockchain_instant: (
        "capo_managedblockchain_query.types.blockchain_instant.BlockchainInstant"
    )
    last_updated_time: NotRequired[
        "capo_managedblockchain_query.types.blockchain_instant.BlockchainInstant"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetTokenBalanceOutputItem:
    out: BatchGetTokenBalanceOutputItem = {}  # type: ignore[typeddict-item]
    if data.get("ownerIdentifier") is not None:
        import capo_managedblockchain_query.types.owner_identifier

        out["owner_identifier"] = (
            capo_managedblockchain_query.types.owner_identifier._deserialize_json(
                data["ownerIdentifier"]
            )
        )
    if data.get("tokenIdentifier") is not None:
        import capo_managedblockchain_query.types.token_identifier

        out["token_identifier"] = (
            capo_managedblockchain_query.types.token_identifier._deserialize_json(
                data["tokenIdentifier"]
            )
        )
    if data.get("balance") is not None:
        out["balance"] = data["balance"]
    else:
        out["balance"] = ""
    if data.get("atBlockchainInstant") is not None:
        import capo_managedblockchain_query.types.blockchain_instant

        out["at_blockchain_instant"] = (
            capo_managedblockchain_query.types.blockchain_instant._deserialize_json(
                data["atBlockchainInstant"]
            )
        )
    else:
        raise DeserializationError(
            "BatchGetTokenBalanceOutputItem.at_blockchain_instant required"
        )
    if data.get("lastUpdatedTime") is not None:
        import capo_managedblockchain_query.types.blockchain_instant

        out["last_updated_time"] = (
            capo_managedblockchain_query.types.blockchain_instant._deserialize_json(
                data["lastUpdatedTime"]
            )
        )
    return out
