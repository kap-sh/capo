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
def _from_query_text(text: str) -> ChangeAction:
    return cast(ChangeAction, text)


def _deserialize_query(el: Element) -> ChangeAction:
    return _from_query_text(el.text or "")
