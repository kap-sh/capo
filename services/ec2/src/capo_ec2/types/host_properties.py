"""Generated from Smithy shape ``com.amazonaws.ec2#HostProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.string


class HostProperties(TypedDict, closed=True):
    cores: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of cores on the Dedicated Host.</p>"""
    instance_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The instance type supported by the Dedicated Host. For example, <code>m5.large</code>. If the host supports multiple instance types, no <b>instanceType</b> is returned.</p>"""
    instance_family: NotRequired["capo_ec2.types.string.String"]
    """<p>The instance family supported by the Dedicated Host. For example, <code>m5</code>.</p>"""
    sockets: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of sockets on the Dedicated Host.</p>"""
    total_v_cpus: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The total number of vCPUs on the Dedicated Host.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> HostProperties:
    out: HostProperties = {}  # type: ignore[typeddict-item]
    child_cores = el.find("cores")
    if child_cores is not None:
        out["cores"] = int(child_cores.text or "")
    child_instance_type = el.find("instanceType")
    if child_instance_type is not None:
        out["instance_type"] = str(child_instance_type.text or "")
    child_instance_family = el.find("instanceFamily")
    if child_instance_family is not None:
        out["instance_family"] = str(child_instance_family.text or "")
    child_sockets = el.find("sockets")
    if child_sockets is not None:
        out["sockets"] = int(child_sockets.text or "")
    child_total_v_cpus = el.find("totalVCpus")
    if child_total_v_cpus is not None:
        out["total_v_cpus"] = int(child_total_v_cpus.text or "")
    return out
