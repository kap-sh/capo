"""Generated from Smithy shape ``com.amazonaws.taxsettings#ListTaxExemptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.pagination_token_string
    import capo_taxsettings.types.tax_exemption_details_map


class ListTaxExemptionsResponse(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_taxsettings.types.pagination_token_string.PaginationTokenString"
    ]
    """<p>The token to retrieve the next set of results. </p>"""
    tax_exemption_details_map: NotRequired[
        "capo_taxsettings.types.tax_exemption_details_map.TaxExemptionDetailsMap"
    ]
    """<p>The tax exemption details map of <code>accountId</code> and tax exemption details. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTaxExemptionsResponse:
    out: ListTaxExemptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("taxExemptionDetailsMap") is not None:
        import capo_taxsettings.types.tax_exemption_details_map

        out["tax_exemption_details_map"] = (
            capo_taxsettings.types.tax_exemption_details_map._deserialize_json(
                data["taxExemptionDetailsMap"]
            )
        )
    return out
