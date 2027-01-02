"""Generated from Smithy shape ``com.amazonaws.lightsail#Region``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.availability_zone_list
    import capo_lightsail.types.region_name
    import capo_lightsail.types.string


class Region(TypedDict, closed=True):
    continent_code: NotRequired["capo_lightsail.types.string.string"]
    """<p>The continent code (<code>NA</code>, meaning North America).</p>"""
    description: NotRequired["capo_lightsail.types.string.string"]
    """<p>The description of the Amazon Web Services Region (<code>This region is recommended to serve users in the eastern United States and eastern Canada</code>).</p>"""
    display_name: NotRequired["capo_lightsail.types.string.string"]
    """<p>The display name (<code>Ohio</code>).</p>"""
    name: NotRequired["capo_lightsail.types.region_name.RegionName"]
    """<p>The region name (<code>us-east-2</code>).</p>"""
    availability_zones: NotRequired[
        "capo_lightsail.types.availability_zone_list.AvailabilityZoneList"
    ]
    """<p>The Availability Zones. Follows the format <code>us-east-2a</code> (case-sensitive).</p>"""
    relational_database_availability_zones: NotRequired[
        "capo_lightsail.types.availability_zone_list.AvailabilityZoneList"
    ]
    """<p>The Availability Zones for databases. Follows the format <code>us-east-2a</code> (case-sensitive).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Region:
    out: Region = {}  # type: ignore[typeddict-item]
    if data.get("continentCode") is not None:
        out["continent_code"] = data["continentCode"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("name") is not None:
        import capo_lightsail.types.region_name

        out["name"] = capo_lightsail.types.region_name._deserialize_aws_json_1_1(
            data["name"]
        )
    if data.get("availabilityZones") is not None:
        import capo_lightsail.types.availability_zone_list

        out["availability_zones"] = (
            capo_lightsail.types.availability_zone_list._deserialize_aws_json_1_1(
                data["availabilityZones"]
            )
        )
    if data.get("relationalDatabaseAvailabilityZones") is not None:
        import capo_lightsail.types.availability_zone_list

        out["relational_database_availability_zones"] = (
            capo_lightsail.types.availability_zone_list._deserialize_aws_json_1_1(
                data["relationalDatabaseAvailabilityZones"]
            )
        )
    return out
