"""Generated from Smithy shape ``com.amazonaws.macie2#IpAddressDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.ip_city
    import capo_macie2.types.ip_country
    import capo_macie2.types.ip_geo_location
    import capo_macie2.types.ip_owner


class IpAddressDetails(TypedDict, closed=True):
    ip_address_v4: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Internet Protocol version 4 (IPv4) address of the device.</p>"""
    ip_city: NotRequired["capo_macie2.types.ip_city.IpCity"]
    """<p>The city that the IP address originated from.</p>"""
    ip_country: NotRequired["capo_macie2.types.ip_country.IpCountry"]
    """<p>The country that the IP address originated from.</p>"""
    ip_geo_location: NotRequired["capo_macie2.types.ip_geo_location.IpGeoLocation"]
    """<p>The geographic coordinates of the location that the IP address originated from.</p>"""
    ip_owner: NotRequired["capo_macie2.types.ip_owner.IpOwner"]
    """<p>The registered owner of the IP address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IpAddressDetails:
    out: IpAddressDetails = {}  # type: ignore[typeddict-item]
    if data.get("ipAddressV4") is not None:
        out["ip_address_v4"] = data["ipAddressV4"]
    if data.get("ipCity") is not None:
        import capo_macie2.types.ip_city

        out["ip_city"] = capo_macie2.types.ip_city._deserialize_json(data["ipCity"])
    if data.get("ipCountry") is not None:
        import capo_macie2.types.ip_country

        out["ip_country"] = capo_macie2.types.ip_country._deserialize_json(
            data["ipCountry"]
        )
    if data.get("ipGeoLocation") is not None:
        import capo_macie2.types.ip_geo_location

        out["ip_geo_location"] = capo_macie2.types.ip_geo_location._deserialize_json(
            data["ipGeoLocation"]
        )
    if data.get("ipOwner") is not None:
        import capo_macie2.types.ip_owner

        out["ip_owner"] = capo_macie2.types.ip_owner._deserialize_json(data["ipOwner"])
    return out
