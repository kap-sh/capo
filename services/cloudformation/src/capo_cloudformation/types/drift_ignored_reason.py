"""Generated from Smithy shape ``com.amazonaws.cloudformation#DriftIgnoredReason``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

DriftIgnoredReason: TypeAlias = Literal[
    "MANAGED_BY_AWS",
    "WRITE_ONLY_PROPERTY",
    "SENSITIVE_PROPERTY",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> DriftIgnoredReason:
    return cast(DriftIgnoredReason, text)


def _deserialize_query(el: Element) -> DriftIgnoredReason:
    return _from_query_text(el.text or "")
