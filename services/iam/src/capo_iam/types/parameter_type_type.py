"""Generated from Smithy shape ``com.amazonaws.iam#parameterTypeType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

parameterTypeType: TypeAlias = Literal[
    "String",
    "StringList",
    "Number",
    "NumberList",
    "Arn",
    "ArnList",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> parameterTypeType:
    return cast(parameterTypeType, text)


def _deserialize_query(el: Element) -> parameterTypeType:
    return _from_query_text(el.text or "")
