"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#GetTokenBalanceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.blockchain_instant
    import capo_managedblockchain_query.types.owner_identifier
    import capo_managedblockchain_query.types.token_identifier


class GetTokenBalanceInput(TypedDict, closed=True):
    token_identifier: (
        "capo_managedblockchain_query.types.token_identifier.TokenIdentifier"
    )
    """<p>The container for the identifier for the token, including the unique token ID and its blockchain network.</p>"""
    owner_identifier: (
        "capo_managedblockchain_query.types.owner_identifier.OwnerIdentifier"
    )
    """<p>The container for the identifier for the owner.</p>"""
    at_blockchain_instant: NotRequired[
        "capo_managedblockchain_query.types.blockchain_instant.BlockchainInstant"
    ]
    """<p>The time for when the TokenBalance is requested or the current time if a time is not provided in the request.</p> <note> <p>This time will only be recorded up to the second.</p> </note>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetTokenBalanceInput) -> dict:
    out: dict = {}
    import capo_managedblockchain_query.types.token_identifier

    out["tokenIdentifier"] = (
        capo_managedblockchain_query.types.token_identifier._serialize_json(
            value["token_identifier"]
        )
    )
    import capo_managedblockchain_query.types.owner_identifier

    out["ownerIdentifier"] = (
        capo_managedblockchain_query.types.owner_identifier._serialize_json(
            value["owner_identifier"]
        )
    )
    if "at_blockchain_instant" in value:
        import capo_managedblockchain_query.types.blockchain_instant

        out["atBlockchainInstant"] = (
            capo_managedblockchain_query.types.blockchain_instant._serialize_json(
                value["at_blockchain_instant"]
            )
        )
    return out
