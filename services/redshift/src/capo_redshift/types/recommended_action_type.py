"""Generated from Smithy shape ``com.amazonaws.redshift#RecommendedActionType``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

RecommendedActionType: TypeAlias = Literal[
    "SQL",
    "CLI",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> RecommendedActionType:
    return cast(RecommendedActionType, text)


def _deserialize_query(el: Element) -> RecommendedActionType:
    return _from_query_text(el.text or "")
