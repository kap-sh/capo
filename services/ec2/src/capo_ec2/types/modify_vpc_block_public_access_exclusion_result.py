"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVpcBlockPublicAccessExclusionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpc_block_public_access_exclusion


class ModifyVpcBlockPublicAccessExclusionResult(TypedDict, closed=True):
    vpc_block_public_access_exclusion: NotRequired[
        "capo_ec2.types.vpc_block_public_access_exclusion.VpcBlockPublicAccessExclusion"
    ]
    """<p>Details related to the exclusion.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ModifyVpcBlockPublicAccessExclusionResult:
    out: ModifyVpcBlockPublicAccessExclusionResult = {}  # type: ignore[typeddict-item]
    child_vpc_block_public_access_exclusion = el.find("vpcBlockPublicAccessExclusion")
    if child_vpc_block_public_access_exclusion is not None:
        import capo_ec2.types.vpc_block_public_access_exclusion

        out["vpc_block_public_access_exclusion"] = (
            capo_ec2.types.vpc_block_public_access_exclusion._deserialize_ec2_query(
                child_vpc_block_public_access_exclusion
            )
        )
    return out
