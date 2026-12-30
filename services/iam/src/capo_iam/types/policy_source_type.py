"""Generated from Smithy shape ``com.amazonaws.iam#PolicySourceType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

PolicySourceType: TypeAlias = Literal[
    "user",
    "group",
    "role",
    "aws-managed",
    "user-managed",
    "resource",
    "none",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> PolicySourceType:
    return cast(PolicySourceType, text)


def deserialize_query(el: Element) -> PolicySourceType:
    return from_query_text(el.text or "")
