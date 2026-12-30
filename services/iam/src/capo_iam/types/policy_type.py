"""Generated from Smithy shape ``com.amazonaws.iam#policyType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

policyType: TypeAlias = Literal[
    "INLINE",
    "MANAGED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> policyType:
    return cast(policyType, text)


def deserialize_query(el: Element) -> policyType:
    return from_query_text(el.text or "")
