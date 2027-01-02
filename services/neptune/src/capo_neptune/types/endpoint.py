"""Generated from Smithy shape ``com.amazonaws.neptune#Endpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.integer
    import capo_neptune.types.string


class Endpoint(TypedDict, closed=True):
    address: NotRequired["capo_neptune.types.string.String"]
    """<p>Specifies the DNS address of the DB instance.</p>"""
    port: NotRequired["capo_neptune.types.integer.Integer"]
    """<p>Specifies the port that the database engine is listening on.</p>"""
    hosted_zone_id: NotRequired["capo_neptune.types.string.String"]
    """<p>Specifies the ID that Amazon Route 53 assigns when you create a hosted zone.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Endpoint:
    out: Endpoint = {}  # type: ignore[typeddict-item]
    child_address = el.find("Address")
    if child_address is not None:
        out["address"] = str(child_address.text or "")
    child_port = el.find("Port")
    if child_port is not None:
        out["port"] = int(child_port.text or "")
    child_hosted_zone_id = el.find("HostedZoneId")
    if child_hosted_zone_id is not None:
        out["hosted_zone_id"] = str(child_hosted_zone_id.text or "")
    return out
