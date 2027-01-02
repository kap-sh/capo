"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessEndpointStatusCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VerifiedAccessEndpointStatusCode: TypeAlias = Literal[
    "pending",
    "active",
    "updating",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VerifiedAccessEndpointStatusCode:
    return cast(VerifiedAccessEndpointStatusCode, text)


def _deserialize_ec2_query(el: Element) -> VerifiedAccessEndpointStatusCode:
    return _from_ec2_query_text(el.text or "")
