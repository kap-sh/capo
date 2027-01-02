"""Generated from Smithy shape ``com.amazonaws.taxsettings#AccountDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.account_id
    import capo_taxsettings.types.account_meta_data
    import capo_taxsettings.types.tax_inheritance_details
    import capo_taxsettings.types.tax_registration_with_jurisdiction


class AccountDetails(TypedDict, closed=True):
    account_id: NotRequired["capo_taxsettings.types.account_id.AccountId"]
    """<p>List of unique account identifiers. </p>"""
    tax_registration: NotRequired[
        "capo_taxsettings.types.tax_registration_with_jurisdiction.TaxRegistrationWithJurisdiction"
    ]
    """<p>Your TRN information. Instead of having full legal address, here TRN information will have jurisdiction details (for example, country code and state/region/province if applicable). </p>"""
    tax_inheritance_details: NotRequired[
        "capo_taxsettings.types.tax_inheritance_details.TaxInheritanceDetails"
    ]
    """<p> Tax inheritance information associated with the account. </p>"""
    account_meta_data: NotRequired[
        "capo_taxsettings.types.account_meta_data.AccountMetaData"
    ]
    """<p> The meta data information associated with the account. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountDetails:
    out: AccountDetails = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("taxRegistration") is not None:
        import capo_taxsettings.types.tax_registration_with_jurisdiction

        out["tax_registration"] = (
            capo_taxsettings.types.tax_registration_with_jurisdiction._deserialize_json(
                data["taxRegistration"]
            )
        )
    if data.get("taxInheritanceDetails") is not None:
        import capo_taxsettings.types.tax_inheritance_details

        out["tax_inheritance_details"] = (
            capo_taxsettings.types.tax_inheritance_details._deserialize_json(
                data["taxInheritanceDetails"]
            )
        )
    if data.get("accountMetaData") is not None:
        import capo_taxsettings.types.account_meta_data

        out["account_meta_data"] = (
            capo_taxsettings.types.account_meta_data._deserialize_json(
                data["accountMetaData"]
            )
        )
    return out
