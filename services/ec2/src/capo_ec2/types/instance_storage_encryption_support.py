"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceStorageEncryptionSupport``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InstanceStorageEncryptionSupport: TypeAlias = Literal[
    "unsupported",
    "required",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> InstanceStorageEncryptionSupport:
    return cast(InstanceStorageEncryptionSupport, text)


def _deserialize_ec2_query(el: Element) -> InstanceStorageEncryptionSupport:
    return _from_ec2_query_text(el.text or "")
