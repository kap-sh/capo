"""Generated from Smithy shape ``com.amazonaws.outposts#Site``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.account_id
    import capo_outposts.types.city
    import capo_outposts.types.country_code
    import capo_outposts.types.rack_physical_properties
    import capo_outposts.types.site_arn
    import capo_outposts.types.site_description
    import capo_outposts.types.site_id
    import capo_outposts.types.site_name
    import capo_outposts.types.site_notes
    import capo_outposts.types.state_or_region
    import capo_outposts.types.tag_map


class Site(TypedDict, closed=True):
    site_id: NotRequired["capo_outposts.types.site_id.SiteId"]
    account_id: NotRequired["capo_outposts.types.account_id.AccountId"]
    name: NotRequired["capo_outposts.types.site_name.SiteName"]
    description: NotRequired["capo_outposts.types.site_description.SiteDescription"]
    tags: NotRequired["capo_outposts.types.tag_map.TagMap"]
    """<p>The site tags.</p>"""
    site_arn: NotRequired["capo_outposts.types.site_arn.SiteArn"]
    notes: NotRequired["capo_outposts.types.site_notes.SiteNotes"]
    """<p> Notes about a site. </p>"""
    operating_address_country_code: NotRequired[
        "capo_outposts.types.country_code.CountryCode"
    ]
    """<p> The ISO-3166 two-letter country code where the hardware is installed and powered on. </p>"""
    operating_address_state_or_region: NotRequired[
        "capo_outposts.types.state_or_region.StateOrRegion"
    ]
    """<p> State or region where the hardware is installed and powered on. </p>"""
    operating_address_city: NotRequired["capo_outposts.types.city.City"]
    """<p> City where the hardware is installed and powered on. </p>"""
    rack_physical_properties: NotRequired[
        "capo_outposts.types.rack_physical_properties.RackPhysicalProperties"
    ]
    """<p> Information about the physical and logistical details for a rack at the site. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Site:
    out: Site = {}  # type: ignore[typeddict-item]
    if data.get("SiteId") is not None:
        out["site_id"] = data["SiteId"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Tags") is not None:
        import capo_outposts.types.tag_map

        out["tags"] = capo_outposts.types.tag_map._deserialize_json(data["Tags"])
    if data.get("SiteArn") is not None:
        out["site_arn"] = data["SiteArn"]
    if data.get("Notes") is not None:
        out["notes"] = data["Notes"]
    if data.get("OperatingAddressCountryCode") is not None:
        out["operating_address_country_code"] = data["OperatingAddressCountryCode"]
    if data.get("OperatingAddressStateOrRegion") is not None:
        out["operating_address_state_or_region"] = data["OperatingAddressStateOrRegion"]
    if data.get("OperatingAddressCity") is not None:
        out["operating_address_city"] = data["OperatingAddressCity"]
    if data.get("RackPhysicalProperties") is not None:
        import capo_outposts.types.rack_physical_properties

        out["rack_physical_properties"] = (
            capo_outposts.types.rack_physical_properties._deserialize_json(
                data["RackPhysicalProperties"]
            )
        )
    return out
