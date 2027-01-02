"""Generated from Smithy shape ``com.amazonaws.securityhub#ActionRemoteIpDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.city
    import capo_securityhub.types.country
    import capo_securityhub.types.geo_location
    import capo_securityhub.types.ip_organization_details
    import capo_securityhub.types.non_empty_string


class ActionRemoteIpDetails(TypedDict, closed=True):
    ip_address_v4: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The IP address.</p>"""
    organization: NotRequired[
        "capo_securityhub.types.ip_organization_details.IpOrganizationDetails"
    ]
    """<p>The internet service provider (ISP) organization associated with the remote IP address.</p>"""
    country: NotRequired["capo_securityhub.types.country.Country"]
    """<p>The country where the remote IP address is located.</p>"""
    city: NotRequired["capo_securityhub.types.city.City"]
    """<p>The city where the remote IP address is located.</p>"""
    geo_location: NotRequired["capo_securityhub.types.geo_location.GeoLocation"]
    """<p>The coordinates of the location of the remote IP address.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ActionRemoteIpDetails) -> dict:
    out: dict = {}
    if "ip_address_v4" in value:
        out["IpAddressV4"] = value["ip_address_v4"]
    if "organization" in value:
        import capo_securityhub.types.ip_organization_details

        out["Organization"] = (
            capo_securityhub.types.ip_organization_details._serialize_json(
                value["organization"]
            )
        )
    if "country" in value:
        import capo_securityhub.types.country

        out["Country"] = capo_securityhub.types.country._serialize_json(
            value["country"]
        )
    if "city" in value:
        import capo_securityhub.types.city

        out["City"] = capo_securityhub.types.city._serialize_json(value["city"])
    if "geo_location" in value:
        import capo_securityhub.types.geo_location

        out["GeoLocation"] = capo_securityhub.types.geo_location._serialize_json(
            value["geo_location"]
        )
    return out


def _deserialize_json(data: dict) -> ActionRemoteIpDetails:
    out: ActionRemoteIpDetails = {}  # type: ignore[typeddict-item]
    if data.get("IpAddressV4") is not None:
        out["ip_address_v4"] = data["IpAddressV4"]
    if data.get("Organization") is not None:
        import capo_securityhub.types.ip_organization_details

        out["organization"] = (
            capo_securityhub.types.ip_organization_details._deserialize_json(
                data["Organization"]
            )
        )
    if data.get("Country") is not None:
        import capo_securityhub.types.country

        out["country"] = capo_securityhub.types.country._deserialize_json(
            data["Country"]
        )
    if data.get("City") is not None:
        import capo_securityhub.types.city

        out["city"] = capo_securityhub.types.city._deserialize_json(data["City"])
    if data.get("GeoLocation") is not None:
        import capo_securityhub.types.geo_location

        out["geo_location"] = capo_securityhub.types.geo_location._deserialize_json(
            data["GeoLocation"]
        )
    return out
