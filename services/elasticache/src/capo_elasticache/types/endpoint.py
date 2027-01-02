"""Generated from Smithy shape ``com.amazonaws.elasticache#Endpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.integer
    import capo_elasticache.types.string


class Endpoint(TypedDict, closed=True):
    address: NotRequired["capo_elasticache.types.string.String"]
    """<p>The DNS hostname of the cache node.</p>"""
    port: NotRequired["capo_elasticache.types.integer.Integer"]
    """<p>The port number that the cache engine is listening on.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Endpoint:
    out: Endpoint = {}  # type: ignore[typeddict-item]
    child_address = el.find("Address")
    if child_address is not None:
        out["address"] = str(child_address.text or "")
    child_port = el.find("Port")
    if child_port is not None:
        out["port"] = int(child_port.text or "")
    return out
