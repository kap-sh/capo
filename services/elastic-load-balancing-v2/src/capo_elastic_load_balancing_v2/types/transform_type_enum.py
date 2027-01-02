"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TransformTypeEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

TransformTypeEnum: TypeAlias = Literal[
    "host-header-rewrite",
    "url-rewrite",
]


# --- awsQuery ser/de ---
def _to_query_text(value: TransformTypeEnum) -> str:
    return value


def _from_query_text(text: str) -> TransformTypeEnum:
    return cast(TransformTypeEnum, text)


def _serialize_query(
    value: TransformTypeEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> TransformTypeEnum:
    return _from_query_text(el.text or "")
