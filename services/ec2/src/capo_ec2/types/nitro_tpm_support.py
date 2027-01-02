"""Generated from Smithy shape ``com.amazonaws.ec2#NitroTpmSupport``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

NitroTpmSupport: TypeAlias = Literal[
    "unsupported",
    "supported",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> NitroTpmSupport:
    return cast(NitroTpmSupport, text)


def _deserialize_ec2_query(el: Element) -> NitroTpmSupport:
    return _from_ec2_query_text(el.text or "")
