"""Generated from Smithy shape ``com.amazonaws.taxsettings#GetTaxRegistrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.account_id


class GetTaxRegistrationRequest(TypedDict, closed=True):
    account_id: NotRequired["capo_taxsettings.types.account_id.AccountId"]
    """<p>Your unique account identifier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetTaxRegistrationRequest) -> dict:
    out: dict = {}
    if "account_id" in value:
        out["accountId"] = value["account_id"]
    return out
