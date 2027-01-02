"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#BatchGetTokenBalanceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.get_token_balance_input_list


class BatchGetTokenBalanceInput(TypedDict, closed=True):
    get_token_balance_inputs: NotRequired[
        "capo_managedblockchain_query.types.get_token_balance_input_list.GetTokenBalanceInputList"
    ]
    """<p>An array of <code>BatchGetTokenBalanceInputItem</code> objects whose balance is being requested.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetTokenBalanceInput) -> dict:
    out: dict = {}
    if "get_token_balance_inputs" in value:
        import capo_managedblockchain_query.types.get_token_balance_input_list

        out["getTokenBalanceInputs"] = (
            capo_managedblockchain_query.types.get_token_balance_input_list._serialize_json(
                value["get_token_balance_inputs"]
            )
        )
    return out
