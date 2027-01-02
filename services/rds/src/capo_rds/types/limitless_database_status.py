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
def _from_query_text(text: str) -> LimitlessDatabaseStatus:
    return cast(LimitlessDatabaseStatus, text)


def _deserialize_query(el: Element) -> LimitlessDatabaseStatus:
    return _from_query_text(el.text or "")
