"""Generated from Smithy shape ``com.amazonaws.route53#AZAffinity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.az_affinity_location_id
    import capo_route_53.types.az_affinity_location_type


class AZAffinity(TypedDict, closed=True):
    location_type: NotRequired[
        "capo_route_53.types.az_affinity_location_type.AZAffinityLocationType"
    ]
    """<p>The level of the location that <code>LocationId</code> identifies. Valid values, from most to least specific:</p> <ul> <li> <p> <code>AvailabilityZone</code>: A single Availability Zone.</p> </li> <li> <p> <code>AvailabilityZoneGroup</code>: A Zone Group, which is a group of Availability Zones in an Amazon Web Services Region.</p> </li> <li> <p> <code>Region</code>: An entire Amazon Web Services Region.</p> </li> <li> <p> <code>Partition</code>: An entire Amazon Web Services partition.</p> </li> <li> <p> <code>Global</code>: All locations.</p> </li> </ul> <p>We recommend that you create a record for the <code>Global</code> location type so that every query gets an answer. Route 53 responds with it when a query matches no more specific record, or when it's the only healthy record that matches. Without a <code>Global</code> record, Route 53 returns a "no answer" response to queries that don't match any other record.</p>"""
    location_id: NotRequired[
        "capo_route_53.types.az_affinity_location_id.AZAffinityLocationId"
    ]
    """<p>The ID of the location. You can specify only generally available Availability Zones and Zone Groups. Zone Group, Region, and partition IDs must belong to a partition that you can use. Specify the ID in lowercase, in the format that corresponds to <code>LocationType</code>:</p> <ul> <li> <p>For <code>AvailabilityZone</code>, the Availability Zone ID (not the Availability Zone name or a Local Zone ID), such as <code>use1-az1</code>.</p> </li> <li> <p>For <code>AvailabilityZoneGroup</code>, the Zone Group that an Availability Zone belongs to (not a Local Zone group), such as <code>us-east-1-zg-1</code>.</p> </li> <li> <p>For <code>Region</code>, the Region code, such as <code>us-east-1</code>.</p> </li> <li> <p>For <code>Partition</code>, the partition name, such as <code>aws</code>.</p> </li> <li> <p>For <code>Global</code>, the value <code>global</code>.</p> </li> </ul>"""


# --- restXml ser/de ---
def _serialize_xml(value: AZAffinity, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "location_type" in value:
        import capo_route_53.types.az_affinity_location_type

        capo_route_53.types.az_affinity_location_type._serialize_xml(
            value["location_type"], el, "LocationType"
        )
    if "location_id" in value:
        SubElement(el, "LocationId").text = str(value["location_id"])


def _deserialize_xml(el: Element) -> AZAffinity:
    out: AZAffinity = {}  # type: ignore[typeddict-item]
    child_location_type = el.find("LocationType")
    if child_location_type is not None:
        import capo_route_53.types.az_affinity_location_type

        out["location_type"] = (
            capo_route_53.types.az_affinity_location_type._deserialize_xml(
                child_location_type
            )
        )
    child_location_id = el.find("LocationId")
    if child_location_id is not None:
        out["location_id"] = str(child_location_id.text or "")
    return out
