"""Generated from Smithy shape ``com.amazonaws.elasticache#IntegrationType``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

IntegrationType: TypeAlias = Literal["dynamodb",]


# --- awsQuery ser/de ---
def _to_query_text(value: IntegrationType) -> str:
    return value


def _from_query_text(text: str) -> IntegrationType:
    return cast(IntegrationType, text)


def _serialize_query(
    value: IntegrationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> IntegrationType:
    return _from_query_text(el.text or "")
