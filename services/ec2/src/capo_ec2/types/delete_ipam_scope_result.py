"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteIpamScopeResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_scope


class DeleteIpamScopeResult(TypedDict, closed=True):
    ipam_scope: NotRequired["capo_ec2.types.ipam_scope.IpamScope"]
    """<p>Information about the results of the deletion.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteIpamScopeResult:
    out: DeleteIpamScopeResult = {}  # type: ignore[typeddict-item]
    child_ipam_scope = el.find("ipamScope")
    if child_ipam_scope is not None:
        import capo_ec2.types.ipam_scope

        out["ipam_scope"] = capo_ec2.types.ipam_scope._deserialize_ec2_query(
            child_ipam_scope
        )
    return out
