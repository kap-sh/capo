"""Generated from Smithy shape ``com.amazonaws.ec2#IpamExternalResourceVerificationTokenSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_external_resource_verification_token

IpamExternalResourceVerificationTokenSet: TypeAlias = list[
    "capo_ec2.types.ipam_external_resource_verification_token.IpamExternalResourceVerificationToken"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamExternalResourceVerificationTokenSet:
    import capo_ec2.types.ipam_external_resource_verification_token

    out: IpamExternalResourceVerificationTokenSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.ipam_external_resource_verification_token._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> IpamExternalResourceVerificationTokenSet:
    import capo_ec2.types.ipam_external_resource_verification_token

    out: IpamExternalResourceVerificationTokenSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.ipam_external_resource_verification_token._deserialize_ec2_query(
                child
            )
        )
    return out
