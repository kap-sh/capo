"""Generated from Smithy shape ``com.amazonaws.redshift#ElasticIpStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.string


class ElasticIpStatus(TypedDict, closed=True):
    elastic_ip: NotRequired["capo_redshift.types.string.String"]
    """<p>The elastic IP (EIP) address for the cluster.</p>"""
    status: NotRequired["capo_redshift.types.string.String"]
    """<p>The status of the elastic IP (EIP) address.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ElasticIpStatus:
    out: ElasticIpStatus = {}  # type: ignore[typeddict-item]
    child_elastic_ip = el.find("ElasticIp")
    if child_elastic_ip is not None:
        out["elastic_ip"] = str(child_elastic_ip.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        out["status"] = str(child_status.text or "")
    return out
