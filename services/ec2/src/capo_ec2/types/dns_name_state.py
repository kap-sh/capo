"""Generated from Smithy shape ``com.amazonaws.ec2#DnsNameState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

DnsNameState: TypeAlias = Literal[
    "pendingVerification",
    "verified",
    "failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> DnsNameState:
    return cast(DnsNameState, text)


def _deserialize_ec2_query(el: Element) -> DnsNameState:
    return _from_ec2_query_text(el.text or "")
