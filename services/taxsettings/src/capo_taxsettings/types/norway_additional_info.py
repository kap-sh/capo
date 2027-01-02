"""Generated from Smithy shape ``com.amazonaws.taxsettings#NorwayAdditionalInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.norway_peppol_id
    import capo_taxsettings.types.norway_tax_registration_number_type


class NorwayAdditionalInfo(TypedDict, closed=True):
    tax_registration_number_type: NotRequired[
        "capo_taxsettings.types.norway_tax_registration_number_type.NorwayTaxRegistrationNumberType"
    ]
    """Treated as TaxRegistrationNumber when absent."""
    peppol_id: NotRequired["capo_taxsettings.types.norway_peppol_id.NorwayPeppolId"]
    """<p>The Peppol ID used for electronic invoicing (e-invoicing) in Norway. Must be a valid 9-digit Norwegian Organisation Number, without the <code>0192</code> scheme prefix.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NorwayAdditionalInfo) -> dict:
    out: dict = {}
    if "tax_registration_number_type" in value:
        import capo_taxsettings.types.norway_tax_registration_number_type

        out["taxRegistrationNumberType"] = (
            capo_taxsettings.types.norway_tax_registration_number_type._serialize_json(
                value["tax_registration_number_type"]
            )
        )
    if "peppol_id" in value:
        out["peppolId"] = value["peppol_id"]
    return out


def _deserialize_json(data: dict) -> NorwayAdditionalInfo:
    out: NorwayAdditionalInfo = {}  # type: ignore[typeddict-item]
    if data.get("taxRegistrationNumberType") is not None:
        import capo_taxsettings.types.norway_tax_registration_number_type

        out["tax_registration_number_type"] = (
            capo_taxsettings.types.norway_tax_registration_number_type._deserialize_json(
                data["taxRegistrationNumberType"]
            )
        )
    if data.get("peppolId") is not None:
        out["peppol_id"] = data["peppolId"]
    return out
