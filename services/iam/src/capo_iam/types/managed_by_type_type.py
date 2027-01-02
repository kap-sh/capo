"""Generated from Smithy shape ``com.amazonaws.iam#managedByTypeType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

managedByTypeType: TypeAlias = Literal["Service",]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> managedByTypeType:
    return cast(managedByTypeType, text)


def _deserialize_query(el: Element) -> managedByTypeType:
    return _from_query_text(el.text or "")
