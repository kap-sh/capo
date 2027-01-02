"""Generated from Smithy shape ``com.amazonaws.iam#policyOwnerEntityType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

policyOwnerEntityType: TypeAlias = Literal[
    "USER",
    "ROLE",
    "GROUP",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> policyOwnerEntityType:
    return cast(policyOwnerEntityType, text)


def _deserialize_query(el: Element) -> policyOwnerEntityType:
    return _from_query_text(el.text or "")
