"""Generated from Smithy shape ``com.amazonaws.taxsettings#MalaysiaAdditionalInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.business_registration_number
    import capo_taxsettings.types.malaysia_service_tax_codes_list
    import capo_taxsettings.types.tax_information_number


class MalaysiaAdditionalInfo(TypedDict, closed=True):
    service_tax_codes: "capo_taxsettings.types.malaysia_service_tax_codes_list.MalaysiaServiceTaxCodesList"
    """<p>List of service tax codes for your TRN in Malaysia.</p>"""
    tax_information_number: NotRequired[
        "capo_taxsettings.types.tax_information_number.TaxInformationNumber"
    ]
    """<p>The tax information number in Malaysia. </p> <p>For individual, you can specify the <code>taxInformationNumber</code> in <code>MalaysiaAdditionalInfo</code> with NRIC type, and a valid MyKad or NRIC number. For business resellers, you must specify a <code>businessRegistrationNumber</code> and <code>taxInformationNumber</code> in <code>MalaysiaAdditionalInfo</code> with a sales and service tax (SST) type and a valid SST number. </p> <p>For business resellers with service codes, you must specify <code>businessRegistrationNumber</code>, <code>taxInformationNumber</code>, and distinct <code>serviceTaxCodes</code> in <code>MalaysiaAdditionalInfo</code> with a SST type and valid sales and service tax (SST) number. By using this API operation, Amazon Web Services registers your self-declaration that you’re an authorized business reseller registered with the Royal Malaysia Customs Department (RMCD), and have a valid SST number.</p>"""
    business_registration_number: NotRequired[
        "capo_taxsettings.types.business_registration_number.BusinessRegistrationNumber"
    ]
    """<p>The tax registration number (TRN) in Malaysia. </p> <p>For individual, you can specify the <code>taxInformationNumber</code> in <code>MalaysiaAdditionalInfo</code> with NRIC type, and a valid MyKad or NRIC number. For business, you must specify a <code>businessRegistrationNumber</code> in <code>MalaysiaAdditionalInfo</code> with a TIN type and tax identification number. For business resellers, you must specify a <code>businessRegistrationNumber</code> and <code>taxInformationNumber</code> in <code>MalaysiaAdditionalInfo</code> with a sales and service tax (SST) type and a valid SST number. </p> <p>For business resellers with service codes, you must specify <code>businessRegistrationNumber</code>, <code>taxInformationNumber</code>, and distinct <code>serviceTaxCodes</code> in <code>MalaysiaAdditionalInfo</code> with a SST type and valid sales and service tax (SST) number. By using this API operation, Amazon Web Services registers your self-declaration that you’re an authorized business reseller registered with the Royal Malaysia Customs Department (RMCD), and have a valid SST number.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MalaysiaAdditionalInfo) -> dict:
    out: dict = {}
    import capo_taxsettings.types.malaysia_service_tax_codes_list

    out["serviceTaxCodes"] = (
        capo_taxsettings.types.malaysia_service_tax_codes_list._serialize_json(
            value.get("service_tax_codes", [])
        )
    )
    if "tax_information_number" in value:
        out["taxInformationNumber"] = value["tax_information_number"]
    if "business_registration_number" in value:
        out["businessRegistrationNumber"] = value["business_registration_number"]
    return out


def _deserialize_json(data: dict) -> MalaysiaAdditionalInfo:
    out: MalaysiaAdditionalInfo = {}  # type: ignore[typeddict-item]
    if data.get("serviceTaxCodes") is not None:
        import capo_taxsettings.types.malaysia_service_tax_codes_list

        out["service_tax_codes"] = (
            capo_taxsettings.types.malaysia_service_tax_codes_list._deserialize_json(
                data["serviceTaxCodes"]
            )
        )
    else:
        out["service_tax_codes"] = []
    if data.get("taxInformationNumber") is not None:
        out["tax_information_number"] = data["taxInformationNumber"]
    if data.get("businessRegistrationNumber") is not None:
        out["business_registration_number"] = data["businessRegistrationNumber"]
    return out
