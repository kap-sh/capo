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
def _from_query_text(text: str) -> AutomaticFailoverStatus:
    return cast(AutomaticFailoverStatus, text)


def _deserialize_query(el: Element) -> AutomaticFailoverStatus:
    return _from_query_text(el.text or "")
