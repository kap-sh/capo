"""Generated from Smithy shape ``com.amazonaws.billingconductor#ListAccountAssociationsOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.account_associations_list
    import capo_billingconductor.types.token


class ListAccountAssociationsOutput(TypedDict, closed=True):
    linked_accounts: NotRequired[
        "capo_billingconductor.types.account_associations_list.AccountAssociationsList"
    ]
    """<p> The list of linked accounts in the payer account. </p>"""
    next_token: NotRequired["capo_billingconductor.types.token.Token"]
    """<p> The pagination token that's used on subsequent calls to get accounts. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAccountAssociationsOutput:
    out: ListAccountAssociationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("LinkedAccounts") is not None:
        import capo_billingconductor.types.account_associations_list

        out["linked_accounts"] = (
            capo_billingconductor.types.account_associations_list._deserialize_json(
                data["LinkedAccounts"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListAccountAssociationsOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "linked_accounts" in value:
        import capo_billingconductor.types.account_associations_list

        out["linked_accounts"] = (
            capo_billingconductor.types.account_associations_list._redact_sensitive(
                value["linked_accounts"]
            )
        )
    return out
