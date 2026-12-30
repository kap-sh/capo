"""Generated from Smithy shape ``com.amazonaws.ec2#EbsEncryptionSupport``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

EbsEncryptionSupport: TypeAlias = Literal[
    "unsupported",
    "supported",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> EbsEncryptionSupport:
    return cast(EbsEncryptionSupport, text)


def deserialize_ec2_query(el: Element) -> EbsEncryptionSupport:
    return from_ec2_query_text(el.text or "")
