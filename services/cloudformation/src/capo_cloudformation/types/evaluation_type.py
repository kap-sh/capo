"""Generated from Smithy shape ``com.amazonaws.cloudformation#EvaluationType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

EvaluationType: TypeAlias = Literal[
    "Static",
    "Dynamic",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> EvaluationType:
    return cast(EvaluationType, text)


def deserialize_query(el: Element) -> EvaluationType:
    return from_query_text(el.text or "")
