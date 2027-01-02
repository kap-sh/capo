"""Generated from Smithy shape ``com.amazonaws.rds#LifecycleSupportName``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

LifecycleSupportName: TypeAlias = Literal[
    "open-source-rds-standard-support",
    "open-source-rds-extended-support",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> LifecycleSupportName:
    return cast(LifecycleSupportName, text)


def _deserialize_query(el: Element) -> LifecycleSupportName:
    return _from_query_text(el.text or "")
