"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPrefixListResolverVersionCreationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamPrefixListResolverVersionCreationStatus: TypeAlias = Literal[
    "pending",
    "success",
    "failure",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamPrefixListResolverVersionCreationStatus:
    return cast(IpamPrefixListResolverVersionCreationStatus, text)


def _deserialize_ec2_query(el: Element) -> IpamPrefixListResolverVersionCreationStatus:
    return _from_ec2_query_text(el.text or "")
