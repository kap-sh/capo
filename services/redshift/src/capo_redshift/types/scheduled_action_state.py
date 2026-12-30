"""Generated from Smithy shape ``com.amazonaws.redshift#ScheduledActionState``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

ScheduledActionState: TypeAlias = Literal[
    "ACTIVE",
    "DISABLED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ScheduledActionState:
    return cast(ScheduledActionState, text)


def deserialize_query(el: Element) -> ScheduledActionState:
    return from_query_text(el.text or "")
