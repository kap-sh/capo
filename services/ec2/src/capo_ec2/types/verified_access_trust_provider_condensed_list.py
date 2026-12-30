"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessTrustProviderCondensedList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.verified_access_trust_provider_condensed

VerifiedAccessTrustProviderCondensedList: TypeAlias = list[
    "capo_ec2.types.verified_access_trust_provider_condensed.VerifiedAccessTrustProviderCondensed"
]


# --- ec2Query ser/de ---
def deserialize_ec2_query(el: Element) -> VerifiedAccessTrustProviderCondensedList:
    import capo_ec2.types.verified_access_trust_provider_condensed

    out: VerifiedAccessTrustProviderCondensedList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.verified_access_trust_provider_condensed.deserialize_ec2_query(
                child
            )
        )
    return out


def deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VerifiedAccessTrustProviderCondensedList:
    import capo_ec2.types.verified_access_trust_provider_condensed

    out: VerifiedAccessTrustProviderCondensedList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.verified_access_trust_provider_condensed.deserialize_ec2_query(
                child
            )
        )
    return out
