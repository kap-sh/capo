"""Generated from Smithy shape ``com.amazonaws.cloudformation#EvaluationType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

EvaluationType: TypeAlias = Literal[
    "Static",
    "Dynamic",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> EvaluationType:
    return cast(EvaluationType, text)


def _deserialize_query(el: Element) -> EvaluationType:
    return _from_query_text(el.text or "")
