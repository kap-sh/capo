"""Generated from Smithy shape ``com.amazonaws.elasticache#AutomaticFailoverStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

AutomaticFailoverStatus: TypeAlias = Literal[
    "enabled",
    "disabled",
    "enabling",
    "disabling",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> AutomaticFailoverStatus:
    return cast(AutomaticFailoverStatus, text)


def deserialize_query(el: Element) -> AutomaticFailoverStatus:
    return from_query_text(el.text or "")
