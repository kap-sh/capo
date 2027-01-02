"""Generated from Smithy shape ``com.amazonaws.taxsettings#BatchGetTaxExemptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.account_ids
    import capo_taxsettings.types.tax_exemption_details_map


class BatchGetTaxExemptionsResponse(TypedDict, closed=True):
    tax_exemption_details_map: NotRequired[
        "capo_taxsettings.types.tax_exemption_details_map.TaxExemptionDetailsMap"
    ]
    """<p>The tax exemption details map of accountId and tax exemption details. </p>"""
    failed_accounts: NotRequired["capo_taxsettings.types.account_ids.AccountIds"]
    """<p>The list of accounts that failed to get tax exemptions. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetTaxExemptionsResponse:
    out: BatchGetTaxExemptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("taxExemptionDetailsMap") is not None:
        import capo_taxsettings.types.tax_exemption_details_map

        out["tax_exemption_details_map"] = (
            capo_taxsettings.types.tax_exemption_details_map._deserialize_json(
                data["taxExemptionDetailsMap"]
            )
        )
    if data.get("failedAccounts") is not None:
        import capo_taxsettings.types.account_ids

        out["failed_accounts"] = capo_taxsettings.types.account_ids._deserialize_json(
            data["failedAccounts"]
        )
    return out
