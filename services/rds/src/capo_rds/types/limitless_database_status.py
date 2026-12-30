"""Generated from Smithy shape ``com.amazonaws.rds#LimitlessDatabaseStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

LimitlessDatabaseStatus: TypeAlias = Literal[
    "active",
    "not-in-use",
    "enabled",
    "disabled",
    "enabling",
    "disabling",
    "modifying-max-capacity",
    "error",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> LimitlessDatabaseStatus:
    return cast(LimitlessDatabaseStatus, text)


def deserialize_query(el: Element) -> LimitlessDatabaseStatus:
    return from_query_text(el.text or "")
