"""Generated from Smithy shape ``com.amazonaws.route53#ResourceRecordSetProtectionKey``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.dns_name
    import capo_route_53.types.rr_type


class ResourceRecordSetProtectionKey(TypedDict, closed=True):
    record_name: "capo_route_53.types.dns_name.DNSName"
    """<p>The name of the protected resource record sets.</p>"""
    record_type: "capo_route_53.types.rr_type.RRType"
    """<p>The DNS record type of the protected resource record sets.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: ResourceRecordSetProtectionKey, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "RecordName").text = str(value["record_name"])
    import capo_route_53.types.rr_type

    capo_route_53.types.rr_type._serialize_xml(value["record_type"], el, "RecordType")
