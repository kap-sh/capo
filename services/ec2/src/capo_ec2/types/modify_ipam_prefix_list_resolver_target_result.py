"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyIpamPrefixListResolverTargetResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_prefix_list_resolver_target


class ModifyIpamPrefixListResolverTargetResult(TypedDict, closed=True):
    ipam_prefix_list_resolver_target: NotRequired[
        "capo_ec2.types.ipam_prefix_list_resolver_target.IpamPrefixListResolverTarget"
    ]
    """<p>Information about the modified IPAM prefix list resolver target.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ModifyIpamPrefixListResolverTargetResult:
    out: ModifyIpamPrefixListResolverTargetResult = {}  # type: ignore[typeddict-item]
    child_ipam_prefix_list_resolver_target = el.find("ipamPrefixListResolverTarget")
    if child_ipam_prefix_list_resolver_target is not None:
        import capo_ec2.types.ipam_prefix_list_resolver_target

        out["ipam_prefix_list_resolver_target"] = (
            capo_ec2.types.ipam_prefix_list_resolver_target._deserialize_ec2_query(
                child_ipam_prefix_list_resolver_target
            )
        )
    return out
