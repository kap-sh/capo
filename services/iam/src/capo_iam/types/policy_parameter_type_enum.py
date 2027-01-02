"""Generated from Smithy shape ``com.amazonaws.iam#PolicyParameterTypeEnum``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

PolicyParameterTypeEnum: TypeAlias = Literal[
    "string",
    "stringList",
]


# --- awsQuery ser/de ---
def _to_query_text(value: PolicyParameterTypeEnum) -> str:
    return value


def _from_query_text(text: str) -> PolicyParameterTypeEnum:
    return cast(PolicyParameterTypeEnum, text)


def _serialize_query(
    value: PolicyParameterTypeEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> PolicyParameterTypeEnum:
    return _from_query_text(el.text or "")
