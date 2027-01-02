"""Generated from Smithy shape ``com.amazonaws.taxsettings#GetTaxExemptionTypesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.tax_exemption_types


class GetTaxExemptionTypesResponse(TypedDict, closed=True):
    tax_exemption_types: NotRequired[
        "capo_taxsettings.types.tax_exemption_types.TaxExemptionTypes"
    ]
    """<p>The supported types of tax exemptions. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTaxExemptionTypesResponse:
    out: GetTaxExemptionTypesResponse = {}  # type: ignore[typeddict-item]
    if data.get("taxExemptionTypes") is not None:
        import capo_taxsettings.types.tax_exemption_types

        out["tax_exemption_types"] = (
            capo_taxsettings.types.tax_exemption_types._deserialize_json(
                data["taxExemptionTypes"]
            )
        )
    return out
