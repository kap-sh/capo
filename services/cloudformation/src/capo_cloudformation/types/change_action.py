"""Generated from Smithy shape ``com.amazonaws.cloudformation#ChangeAction``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ChangeAction: TypeAlias = Literal[
    "Add",
    "Modify",
    "Remove",
    "Import",
    "Dynamic",
    "SyncWithActual",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ChangeAction:
    return cast(ChangeAction, text)


def deserialize_query(el: Element) -> ChangeAction:
    return from_query_text(el.text or "")
