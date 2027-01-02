"""Generated from Smithy shape ``com.amazonaws.taxsettings#UnitedArabEmiratesAdditionalInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.uae_emirates_id
    import capo_taxsettings.types.uae_peppol_id
    import capo_taxsettings.types.uae_tax_registration_number_type
    import capo_taxsettings.types.uae_trade_license_number


class UnitedArabEmiratesAdditionalInfo(TypedDict, closed=True):
    tax_registration_number_type: NotRequired[
        "capo_taxsettings.types.uae_tax_registration_number_type.UaeTaxRegistrationNumberType"
    ]
    """<p>The type of your TRN in the United Arab Emirates. Valid values are <code>VATTaxRegistrationNumber</code> and <code>LocalTaxRegistrationNumber</code> (Corporate Tax). This field must be provided.</p>"""
    peppol_id: NotRequired["capo_taxsettings.types.uae_peppol_id.UaePeppolId"]
    """<p>The Peppol ID used for electronic invoicing (e-invoicing) in the United Arab Emirates. Optional. Must be a 10-digit number.</p>"""
    trade_license_number: NotRequired[
        "capo_taxsettings.types.uae_trade_license_number.UaeTradeLicenseNumber"
    ]
    """<p>Your trade license number in the United Arab Emirates. Optional. Must be a 10-digit number.</p>"""
    emirates_id: NotRequired["capo_taxsettings.types.uae_emirates_id.UaeEmiratesId"]
    """<p>Your Emirates ID. Optional. Must be in the format <code>784-YYYY-NNNNNNN-N</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UnitedArabEmiratesAdditionalInfo) -> dict:
    out: dict = {}
    if "tax_registration_number_type" in value:
        import capo_taxsettings.types.uae_tax_registration_number_type

        out["taxRegistrationNumberType"] = (
            capo_taxsettings.types.uae_tax_registration_number_type._serialize_json(
                value["tax_registration_number_type"]
            )
        )
    if "peppol_id" in value:
        out["peppolId"] = value["peppol_id"]
    if "trade_license_number" in value:
        out["tradeLicenseNumber"] = value["trade_license_number"]
    if "emirates_id" in value:
        out["emiratesId"] = value["emirates_id"]
    return out


def _deserialize_json(data: dict) -> UnitedArabEmiratesAdditionalInfo:
    out: UnitedArabEmiratesAdditionalInfo = {}  # type: ignore[typeddict-item]
    if data.get("taxRegistrationNumberType") is not None:
        import capo_taxsettings.types.uae_tax_registration_number_type

        out["tax_registration_number_type"] = (
            capo_taxsettings.types.uae_tax_registration_number_type._deserialize_json(
                data["taxRegistrationNumberType"]
            )
        )
    if data.get("peppolId") is not None:
        out["peppol_id"] = data["peppolId"]
    if data.get("tradeLicenseNumber") is not None:
        out["trade_license_number"] = data["tradeLicenseNumber"]
    if data.get("emiratesId") is not None:
        out["emirates_id"] = data["emiratesId"]
    return out
