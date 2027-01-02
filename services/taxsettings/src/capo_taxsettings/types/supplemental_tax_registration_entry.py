"""Generated from Smithy shape ``com.amazonaws.taxsettings#SupplementalTaxRegistrationEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.address
    import capo_taxsettings.types.legal_name
    import capo_taxsettings.types.registration_id
    import capo_taxsettings.types.supplemental_tax_registration_type


class SupplementalTaxRegistrationEntry(TypedDict, closed=True):
    registration_id: "capo_taxsettings.types.registration_id.RegistrationId"
    """<p> The supplemental TRN unique identifier. </p>"""
    registration_type: "capo_taxsettings.types.supplemental_tax_registration_type.SupplementalTaxRegistrationType"
    """<p> Type of supplemental TRN. Currently, this can only be VAT. </p>"""
    legal_name: "capo_taxsettings.types.legal_name.LegalName"
    """<p> The legal name associated with your TRN registration. </p>"""
    address: "capo_taxsettings.types.address.Address"


# --- restJson1 ser/de ---
def _serialize_json(value: SupplementalTaxRegistrationEntry) -> dict:
    out: dict = {}
    out["registrationId"] = value["registration_id"]
    import capo_taxsettings.types.supplemental_tax_registration_type

    out["registrationType"] = (
        capo_taxsettings.types.supplemental_tax_registration_type._serialize_json(
            value["registration_type"]
        )
    )
    out["legalName"] = value["legal_name"]
    import capo_taxsettings.types.address

    out["address"] = capo_taxsettings.types.address._serialize_json(value["address"])
    return out
