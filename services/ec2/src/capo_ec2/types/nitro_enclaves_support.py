"""Generated from Smithy shape ``com.amazonaws.ec2#NitroEnclavesSupport``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

NitroEnclavesSupport: TypeAlias = Literal[
    "unsupported",
    "supported",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> NitroEnclavesSupport:
    return cast(NitroEnclavesSupport, text)


def _deserialize_ec2_query(el: Element) -> NitroEnclavesSupport:
    return _from_ec2_query_text(el.text or "")
