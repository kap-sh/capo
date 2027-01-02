"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#CreateAccessPointOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.dns_name


class CreateAccessPointOutput(TypedDict, closed=True):
    dns_name: NotRequired["capo_elastic_load_balancing.types.dns_name.DNSName"]
    """<p>The DNS name of the load balancer.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateAccessPointOutput:
    out: CreateAccessPointOutput = {}  # type: ignore[typeddict-item]
    child_dns_name = el.find("DNSName")
    if child_dns_name is not None:
        out["dns_name"] = str(child_dns_name.text or "")
    return out
