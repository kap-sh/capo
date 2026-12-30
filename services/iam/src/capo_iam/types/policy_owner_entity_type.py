"""Generated from Smithy shape ``com.amazonaws.iam#policyOwnerEntityType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

policyOwnerEntityType: TypeAlias = Literal[
    "USER",
    "ROLE",
    "GROUP",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> policyOwnerEntityType:
    return cast(policyOwnerEntityType, text)


def deserialize_query(el: Element) -> policyOwnerEntityType:
    return from_query_text(el.text or "")
