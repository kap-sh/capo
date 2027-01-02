"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVpcClassicLinkResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpc_classic_link_list


class DescribeVpcClassicLinkResult(TypedDict, closed=True):
    vpcs: NotRequired["capo_ec2.types.vpc_classic_link_list.VpcClassicLinkList"]
    """<p>The ClassicLink status of the VPCs.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeVpcClassicLinkResult:
    out: DescribeVpcClassicLinkResult = {}  # type: ignore[typeddict-item]
    child_vpcs = el.find("vpcSet")
    if child_vpcs is not None:
        import capo_ec2.types.vpc_classic_link_list

        out["vpcs"] = capo_ec2.types.vpc_classic_link_list._deserialize_ec2_query(
            child_vpcs
        )
    return out
