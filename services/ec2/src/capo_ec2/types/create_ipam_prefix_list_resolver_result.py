"""Generated from Smithy shape ``com.amazonaws.ec2#CreateIpamPrefixListResolverResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_prefix_list_resolver


class CreateIpamPrefixListResolverResult(TypedDict, closed=True):
    ipam_prefix_list_resolver: NotRequired[
        "capo_ec2.types.ipam_prefix_list_resolver.IpamPrefixListResolver"
    ]
    """<p>Information about the IPAM prefix list resolver that was created.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateIpamPrefixListResolverResult:
    out: CreateIpamPrefixListResolverResult = {}  # type: ignore[typeddict-item]
    child_ipam_prefix_list_resolver = el.find("ipamPrefixListResolver")
    if child_ipam_prefix_list_resolver is not None:
        import capo_ec2.types.ipam_prefix_list_resolver

        out["ipam_prefix_list_resolver"] = (
            capo_ec2.types.ipam_prefix_list_resolver._deserialize_ec2_query(
                child_ipam_prefix_list_resolver
            )
        )
    return out
