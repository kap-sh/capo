"""Generated from Smithy shape ``com.amazonaws.ec2#InitializationType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InitializationType: TypeAlias = Literal[
    "default",
    "provisioned-rate",
    "volume-copy",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> InitializationType:
    return cast(InitializationType, text)


def _deserialize_ec2_query(el: Element) -> InitializationType:
    return _from_ec2_query_text(el.text or "")
