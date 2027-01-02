"""Generated from Smithy shape ``com.amazonaws.taxsettings#PutTaxRegistrationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.account_id
    import capo_taxsettings.types.tax_registration_entry


class PutTaxRegistrationRequest(TypedDict, closed=True):
    account_id: NotRequired["capo_taxsettings.types.account_id.AccountId"]
    """<p>Your unique account identifier. </p>"""
    tax_registration_entry: (
        "capo_taxsettings.types.tax_registration_entry.TaxRegistrationEntry"
    )
    """<p> Your TRN information that will be stored to the account mentioned in <code>accountId</code>. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutTaxRegistrationRequest) -> dict:
    out: dict = {}
    if "account_id" in value:
        out["accountId"] = value["account_id"]
    import capo_taxsettings.types.tax_registration_entry

    out["taxRegistrationEntry"] = (
        capo_taxsettings.types.tax_registration_entry._serialize_json(
            value["tax_registration_entry"]
        )
    )
    return out


def _redact_sensitive(value: PutTaxRegistrationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tax_registration_entry" in value:
        out["tax_registration_entry"] = "*** Sensitive Data Redacted ***"
    return out
