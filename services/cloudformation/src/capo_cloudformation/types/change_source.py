"""Generated from Smithy shape ``com.amazonaws.cloudformation#ChangeSource``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ChangeSource: TypeAlias = Literal[
    "ResourceReference",
    "ParameterReference",
    "ResourceAttribute",
    "DirectModification",
    "Automatic",
    "NoModification",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ChangeSource:
    return cast(ChangeSource, text)


def _deserialize_query(el: Element) -> ChangeSource:
    return _from_query_text(el.text or "")
