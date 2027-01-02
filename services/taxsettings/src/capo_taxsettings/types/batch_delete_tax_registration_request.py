"""Generated from Smithy shape ``com.amazonaws.taxsettings#BatchDeleteTaxRegistrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.account_ids


class BatchDeleteTaxRegistrationRequest(TypedDict, closed=True):
    account_ids: "capo_taxsettings.types.account_ids.AccountIds"
    """<p>List of unique account identifiers. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDeleteTaxRegistrationRequest) -> dict:
    out: dict = {}
    import capo_taxsettings.types.account_ids

    out["accountIds"] = capo_taxsettings.types.account_ids._serialize_json(
        value["account_ids"]
    )
    return out
