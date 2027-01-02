"""Generated from Smithy shape ``com.amazonaws.ec2#AvailabilityZone``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.availability_zone_geography_list
    import capo_ec2.types.availability_zone_message_list
    import capo_ec2.types.availability_zone_opt_in_status
    import capo_ec2.types.availability_zone_state
    import capo_ec2.types.availability_zone_sub_geography_list
    import capo_ec2.types.string


class AvailabilityZone(TypedDict, closed=True):
    opt_in_status: NotRequired[
        "capo_ec2.types.availability_zone_opt_in_status.AvailabilityZoneOptInStatus"
    ]
    """<p>For Availability Zones, this parameter always has the value of <code>opt-in-not-required</code>.</p> <p>For Local Zones and Wavelength Zones, this parameter is the opt-in status. The possible values are <code>opted-in</code> and <code>not-opted-in</code>.</p>"""
    messages: NotRequired[
        "capo_ec2.types.availability_zone_message_list.AvailabilityZoneMessageList"
    ]
    """<p>Any messages about the Availability Zone, Local Zone, or Wavelength Zone.</p>"""
    region_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the Region.</p>"""
    zone_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the Availability Zone, Local Zone, or Wavelength Zone.</p>"""
    zone_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Availability Zone, Local Zone, or Wavelength Zone.</p>"""
    group_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the zone group. For example:</p> <ul> <li> <p>Availability Zones - <code>us-east-1-zg-1</code> </p> </li> <li> <p>Local Zones - <code>us-west-2-lax-1</code> </p> </li> <li> <p>Wavelength Zones - <code>us-east-1-wl1-bos-wlz-1</code> </p> </li> </ul>"""
    network_border_group: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the network border group.</p>"""
    zone_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of zone.</p> <p>Valid values: <code>availability-zone</code> | <code>local-zone</code> | <code>wavelength-zone</code> </p>"""
    parent_zone_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the zone that handles some of the Local Zone or Wavelength Zone control plane operations, such as API calls.</p>"""
    parent_zone_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the zone that handles some of the Local Zone or Wavelength Zone control plane operations, such as API calls.</p>"""
    group_long_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The long name of the Availability Zone group, Local Zone group, or Wavelength Zone group.</p>"""
    geography: NotRequired[
        "capo_ec2.types.availability_zone_geography_list.AvailabilityZoneGeographyList"
    ]
    """<p>The geography information for the Availability Zone or Local Zone. The geography is returned as a list.</p>"""
    sub_geography: NotRequired[
        "capo_ec2.types.availability_zone_sub_geography_list.AvailabilityZoneSubGeographyList"
    ]
    """<p>The sub-geography information for the Availability Zone or Local Zone. The sub-geography is returned as a list.</p>"""
    state: NotRequired["capo_ec2.types.availability_zone_state.AvailabilityZoneState"]
    """<p>The state of the Availability Zone, Local Zone, or Wavelength Zone. The possible values are <code>available</code>, <code>unavailable</code>, and <code>constrained</code>.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AvailabilityZone:
    out: AvailabilityZone = {}  # type: ignore[typeddict-item]
    child_opt_in_status = el.find("optInStatus")
    if child_opt_in_status is not None:
        import capo_ec2.types.availability_zone_opt_in_status

        out["opt_in_status"] = (
            capo_ec2.types.availability_zone_opt_in_status._deserialize_ec2_query(
                child_opt_in_status
            )
        )
    child_messages = el.find("messageSet")
    if child_messages is not None:
        import capo_ec2.types.availability_zone_message_list

        out["messages"] = (
            capo_ec2.types.availability_zone_message_list._deserialize_ec2_query(
                child_messages
            )
        )
    child_region_name = el.find("regionName")
    if child_region_name is not None:
        out["region_name"] = str(child_region_name.text or "")
    child_zone_name = el.find("zoneName")
    if child_zone_name is not None:
        out["zone_name"] = str(child_zone_name.text or "")
    child_zone_id = el.find("zoneId")
    if child_zone_id is not None:
        out["zone_id"] = str(child_zone_id.text or "")
    child_group_name = el.find("groupName")
    if child_group_name is not None:
        out["group_name"] = str(child_group_name.text or "")
    child_network_border_group = el.find("networkBorderGroup")
    if child_network_border_group is not None:
        out["network_border_group"] = str(child_network_border_group.text or "")
    child_zone_type = el.find("zoneType")
    if child_zone_type is not None:
        out["zone_type"] = str(child_zone_type.text or "")
    child_parent_zone_name = el.find("parentZoneName")
    if child_parent_zone_name is not None:
        out["parent_zone_name"] = str(child_parent_zone_name.text or "")
    child_parent_zone_id = el.find("parentZoneId")
    if child_parent_zone_id is not None:
        out["parent_zone_id"] = str(child_parent_zone_id.text or "")
    child_group_long_name = el.find("groupLongName")
    if child_group_long_name is not None:
        out["group_long_name"] = str(child_group_long_name.text or "")
    child_geography = el.find("geographySet")
    if child_geography is not None:
        import capo_ec2.types.availability_zone_geography_list

        out["geography"] = (
            capo_ec2.types.availability_zone_geography_list._deserialize_ec2_query(
                child_geography
            )
        )
    child_sub_geography = el.find("subGeographySet")
    if child_sub_geography is not None:
        import capo_ec2.types.availability_zone_sub_geography_list

        out["sub_geography"] = (
            capo_ec2.types.availability_zone_sub_geography_list._deserialize_ec2_query(
                child_sub_geography
            )
        )
    child_state = el.find("zoneState")
    if child_state is not None:
        import capo_ec2.types.availability_zone_state

        out["state"] = capo_ec2.types.availability_zone_state._deserialize_ec2_query(
            child_state
        )
    return out
