"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#Address``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.address_line
    import capo_partnercentral_channel.types.city
    import capo_partnercentral_channel.types.country_code
    import capo_partnercentral_channel.types.postal_code
    import capo_partnercentral_channel.types.state_or_region


class Address(TypedDict, closed=True):
    city: "capo_partnercentral_channel.types.city.City"
    """<p>The city or locality.</p>"""
    state_or_region: "capo_partnercentral_channel.types.state_or_region.StateOrRegion"
    """<p>The state, province, or prefecture.</p>"""
    postal_code: "capo_partnercentral_channel.types.postal_code.PostalCode"
    """<p>The postal code.</p>"""
    country_code: "capo_partnercentral_channel.types.country_code.CountryCode"
    """<p>The two-letter ISO 3166-1 country code.</p>"""
    address_line: "capo_partnercentral_channel.types.address_line.AddressLine"
    """<p>The first line of the street address.</p>"""
    address_line2: NotRequired[
        "capo_partnercentral_channel.types.address_line.AddressLine"
    ]
    """<p>The second line of the street address.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Address) -> dict:
    out: dict = {}
    out["city"] = value["city"]
    out["stateOrRegion"] = value["state_or_region"]
    out["postalCode"] = value["postal_code"]
    out["countryCode"] = value["country_code"]
    out["addressLine"] = value["address_line"]
    if "address_line2" in value:
        out["addressLine2"] = value["address_line2"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> Address:
    out: Address = {}  # type: ignore[typeddict-item]
    if data.get("city") is not None:
        out["city"] = data["city"]
    else:
        out["city"] = ""
    if data.get("stateOrRegion") is not None:
        out["state_or_region"] = data["stateOrRegion"]
    else:
        out["state_or_region"] = ""
    if data.get("postalCode") is not None:
        out["postal_code"] = data["postalCode"]
    else:
        out["postal_code"] = ""
    if data.get("countryCode") is not None:
        out["country_code"] = data["countryCode"]
    else:
        out["country_code"] = ""
    if data.get("addressLine") is not None:
        out["address_line"] = data["addressLine"]
    else:
        out["address_line"] = ""
    if data.get("addressLine2") is not None:
        out["address_line2"] = data["addressLine2"]
    return out
