"""Generated from Smithy shape ``com.amazonaws.taxsettings#PolandAdditionalInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.individual_registration_number
    import capo_taxsettings.types.poland_tax_registration_number_type


class PolandAdditionalInfo(TypedDict, closed=True):
    individual_registration_number: NotRequired[
        "capo_taxsettings.types.individual_registration_number.IndividualRegistrationNumber"
    ]
    """<p> The individual tax registration number (NIP). Individual NIP is valid for other taxes excluding VAT purposes. </p>"""
    is_group_vat_enabled: NotRequired["bool"]
    """<p> True if your business is a member of a VAT group with a NIP active for VAT purposes. Otherwise, this is false. </p>"""
    tax_registration_number_type: NotRequired[
        "capo_taxsettings.types.poland_tax_registration_number_type.PolandTaxRegistrationNumberType"
    ]
    """<p>The tax registration number type. Valid values are <code>EUTaxRegistrationNumber</code>, <code>LocalTaxRegistrationNumber</code>, or <code>LocalRegistrationNumber</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PolandAdditionalInfo) -> dict:
    out: dict = {}
    if "individual_registration_number" in value:
        out["individualRegistrationNumber"] = value["individual_registration_number"]
    if "is_group_vat_enabled" in value:
        out["isGroupVatEnabled"] = value["is_group_vat_enabled"]
    if "tax_registration_number_type" in value:
        import capo_taxsettings.types.poland_tax_registration_number_type

        out["taxRegistrationNumberType"] = (
            capo_taxsettings.types.poland_tax_registration_number_type._serialize_json(
                value["tax_registration_number_type"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PolandAdditionalInfo:
    out: PolandAdditionalInfo = {}  # type: ignore[typeddict-item]
    if data.get("individualRegistrationNumber") is not None:
        out["individual_registration_number"] = data["individualRegistrationNumber"]
    if data.get("isGroupVatEnabled") is not None:
        out["is_group_vat_enabled"] = data["isGroupVatEnabled"]
    if data.get("taxRegistrationNumberType") is not None:
        import capo_taxsettings.types.poland_tax_registration_number_type

        out["tax_registration_number_type"] = (
            capo_taxsettings.types.poland_tax_registration_number_type._deserialize_json(
                data["taxRegistrationNumberType"]
            )
        )
    return out
