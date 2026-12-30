"""Generated from Smithy shape ``com.amazonaws.ec2#ClientCertificateRevocationListStatusCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ClientCertificateRevocationListStatusCode: TypeAlias = Literal[
    "pending",
    "active",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> ClientCertificateRevocationListStatusCode:
    return cast(ClientCertificateRevocationListStatusCode, text)


def deserialize_ec2_query(el: Element) -> ClientCertificateRevocationListStatusCode:
    return from_ec2_query_text(el.text or "")
