"""Generated from Smithy shape ``com.amazonaws.ec2#FindingsFound``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FindingsFound: TypeAlias = Literal[
    "true",
    "false",
    "unknown",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> FindingsFound:
    return cast(FindingsFound, text)


def _deserialize_ec2_query(el: Element) -> FindingsFound:
    return _from_ec2_query_text(el.text or "")
