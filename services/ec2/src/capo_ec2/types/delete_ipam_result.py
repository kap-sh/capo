"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteIpamResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam


class DeleteIpamResult(TypedDict, closed=True):
    ipam: NotRequired["capo_ec2.types.ipam.Ipam"]
    """<p>Information about the results of the deletion.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteIpamResult:
    out: DeleteIpamResult = {}  # type: ignore[typeddict-item]
    child_ipam = el.find("ipam")
    if child_ipam is not None:
        import capo_ec2.types.ipam

        out["ipam"] = capo_ec2.types.ipam._deserialize_ec2_query(child_ipam)
    return out
