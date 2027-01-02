"""Generated from Smithy shape ``com.amazonaws.macie2#BatchUpdateAutomatedDiscoveryAccountsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_automated_discovery_account_update


class BatchUpdateAutomatedDiscoveryAccountsRequest(TypedDict, closed=True):
    accounts: NotRequired[
        "capo_macie2.types.__list_of_automated_discovery_account_update.__listOfAutomatedDiscoveryAccountUpdate"
    ]
    """<p>An array of objects, one for each account to change the status of automated sensitive data discovery for. Each object specifies the Amazon Web Services account ID for an account and a new status for that account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchUpdateAutomatedDiscoveryAccountsRequest) -> dict:
    out: dict = {}
    if "accounts" in value:
        import capo_macie2.types.__list_of_automated_discovery_account_update

        out["accounts"] = (
            capo_macie2.types.__list_of_automated_discovery_account_update._serialize_json(
                value["accounts"]
            )
        )
    return out
