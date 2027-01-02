"""Generated from Smithy shape ``com.amazonaws.cloudformation#TemplateStage``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

TemplateStage: TypeAlias = Literal[
    "Original",
    "Processed",
]


# --- awsQuery ser/de ---
def _to_query_text(value: TemplateStage) -> str:
    return value


def _from_query_text(text: str) -> TemplateStage:
    return cast(TemplateStage, text)


def _serialize_query(
    value: TemplateStage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> TemplateStage:
    return _from_query_text(el.text or "")
