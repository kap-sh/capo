"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPolicyAllocationRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.ipam_pool_id


class IpamPolicyAllocationRuleRequest(TypedDict, closed=True):
    source_ipam_pool_id: NotRequired["capo_ec2.types.ipam_pool_id.IpamPoolId"]
    """<p>The ID of the source IPAM pool for the requested allocation rule.</p> <p>An IPAM pool is a collection of IP addresses in IPAM that can be allocated to Amazon Web Services resources.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: IpamPolicyAllocationRuleRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source_ipam_pool_id" in value:
        pairs.append(
            (f"{key_prefix}SourceIpamPoolId", str(value["source_ipam_pool_id"]))
        )
