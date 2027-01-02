"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessTrustProviderList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.verified_access_trust_provider

VerifiedAccessTrustProviderList: TypeAlias = list[
    "capo_ec2.types.verified_access_trust_provider.VerifiedAccessTrustProvider"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessTrustProviderList:
    import capo_ec2.types.verified_access_trust_provider

    out: VerifiedAccessTrustProviderList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.verified_access_trust_provider._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VerifiedAccessTrustProviderList:
    import capo_ec2.types.verified_access_trust_provider

    out: VerifiedAccessTrustProviderList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.verified_access_trust_provider._deserialize_ec2_query(child)
        )
    return out


def _redact_sensitive(value: VerifiedAccessTrustProviderList) -> list[Any]:
    import capo_ec2.types.verified_access_trust_provider

    return [
        capo_ec2.types.verified_access_trust_provider._redact_sensitive(item)
        for item in value
    ]
