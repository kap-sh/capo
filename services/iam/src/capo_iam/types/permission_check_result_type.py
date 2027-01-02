"""Generated from Smithy shape ``com.amazonaws.iam#permissionCheckResultType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

permissionCheckResultType: TypeAlias = Literal[
    "ALLOWED",
    "DENIED",
    "UNSURE",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> permissionCheckResultType:
    return cast(permissionCheckResultType, text)


def _deserialize_query(el: Element) -> permissionCheckResultType:
    return _from_query_text(el.text or "")
