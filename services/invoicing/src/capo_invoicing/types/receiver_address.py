"""Generated from Smithy shape ``com.amazonaws.invoicing#ReceiverAddress``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.basic_string


class ReceiverAddress(TypedDict, closed=True):
    address_line1: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The first line of the address. </p>"""
    address_line2: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The second line of the address, if applicable. </p>"""
    address_line3: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The third line of the address, if applicable. </p>"""
    district_or_county: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The district or country the address is located in. </p>"""
    city: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The city that the address is in. </p>"""
    state_or_region: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The state, region, or province the address is located. </p>"""
    country_code: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The country code for the country the address is in. </p>"""
    company_name: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> A unique company name. </p>"""
    postal_code: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The postal code associated with the address. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ReceiverAddress:
    out: ReceiverAddress = {}  # type: ignore[typeddict-item]
    if data.get("AddressLine1") is not None:
        out["address_line1"] = data["AddressLine1"]
    if data.get("AddressLine2") is not None:
        out["address_line2"] = data["AddressLine2"]
    if data.get("AddressLine3") is not None:
        out["address_line3"] = data["AddressLine3"]
    if data.get("DistrictOrCounty") is not None:
        out["district_or_county"] = data["DistrictOrCounty"]
    if data.get("City") is not None:
        out["city"] = data["City"]
    if data.get("StateOrRegion") is not None:
        out["state_or_region"] = data["StateOrRegion"]
    if data.get("CountryCode") is not None:
        out["country_code"] = data["CountryCode"]
    if data.get("CompanyName") is not None:
        out["company_name"] = data["CompanyName"]
    if data.get("PostalCode") is not None:
        out["postal_code"] = data["PostalCode"]
    return out
