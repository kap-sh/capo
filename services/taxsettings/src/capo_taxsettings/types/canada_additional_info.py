"""Generated from Smithy shape ``com.amazonaws.taxsettings#CanadaAdditionalInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.canada_provincial_sales_tax_id_string
    import capo_taxsettings.types.canada_quebec_sales_tax_number_string
    import capo_taxsettings.types.canada_retail_sales_tax_number_string


class CanadaAdditionalInfo(TypedDict, closed=True):
    provincial_sales_tax_id: NotRequired[
        "capo_taxsettings.types.canada_provincial_sales_tax_id_string.CanadaProvincialSalesTaxIdString"
    ]
    """<p> The provincial sales tax ID for your TRN in Canada. This parameter can represent the following: </p> <ul> <li> <p>Provincial sales tax ID number for British Columbia and Saskatchewan provinces</p> </li> <li> <p>Manitoba retail sales tax ID number for Manitoba province</p> </li> <li> <p>Quebec sales tax ID number for Quebec province</p> </li> </ul> <p>The Tax Setting API only accepts this parameter if the TRN is specified for the previous provinces. For other provinces, the Tax Settings API doesn't accept this parameter. </p>"""
    canada_quebec_sales_tax_number: NotRequired[
        "capo_taxsettings.types.canada_quebec_sales_tax_number_string.CanadaQuebecSalesTaxNumberString"
    ]
    """<p> The Quebec Sales Tax ID number. Leave blank if you do not have a Quebec Sales Tax ID number. </p>"""
    canada_retail_sales_tax_number: NotRequired[
        "capo_taxsettings.types.canada_retail_sales_tax_number_string.CanadaRetailSalesTaxNumberString"
    ]
    """<p> Manitoba Retail Sales Tax ID number. Customers purchasing Amazon Web Services services for resale in Manitoba must provide a valid Retail Sales Tax ID number for Manitoba. Leave this blank if you do not have a Retail Sales Tax ID number in Manitoba or are not purchasing Amazon Web Services services for resale. </p>"""
    is_reseller_account: NotRequired["bool"]
    """<p> The value for this parameter must be <code>true</code> if the <code>provincialSalesTaxId</code> value is provided for a TRN in British Columbia, Saskatchewan, or Manitoba provinces. </p> <p>To claim a provincial sales tax (PST) and retail sales tax (RST) reseller exemption, you must confirm that purchases from this account were made for resale. Otherwise, remove the PST or RST number from the <code>provincialSalesTaxId</code> parameter from your request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CanadaAdditionalInfo) -> dict:
    out: dict = {}
    if "provincial_sales_tax_id" in value:
        out["provincialSalesTaxId"] = value["provincial_sales_tax_id"]
    if "canada_quebec_sales_tax_number" in value:
        out["canadaQuebecSalesTaxNumber"] = value["canada_quebec_sales_tax_number"]
    if "canada_retail_sales_tax_number" in value:
        out["canadaRetailSalesTaxNumber"] = value["canada_retail_sales_tax_number"]
    if "is_reseller_account" in value:
        out["isResellerAccount"] = value["is_reseller_account"]
    return out


def _deserialize_json(data: dict) -> CanadaAdditionalInfo:
    out: CanadaAdditionalInfo = {}  # type: ignore[typeddict-item]
    if data.get("provincialSalesTaxId") is not None:
        out["provincial_sales_tax_id"] = data["provincialSalesTaxId"]
    if data.get("canadaQuebecSalesTaxNumber") is not None:
        out["canada_quebec_sales_tax_number"] = data["canadaQuebecSalesTaxNumber"]
    if data.get("canadaRetailSalesTaxNumber") is not None:
        out["canada_retail_sales_tax_number"] = data["canadaRetailSalesTaxNumber"]
    if data.get("isResellerAccount") is not None:
        out["is_reseller_account"] = data["isResellerAccount"]
    return out
