"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TargetTypeEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

TargetTypeEnum: TypeAlias = Literal[
    "instance",
    "ip",
    "lambda",
    "alb",
]


# --- awsQuery ser/de ---
def _to_query_text(value: TargetTypeEnum) -> str:
    return value


def _from_query_text(text: str) -> TargetTypeEnum:
    return cast(TargetTypeEnum, text)


def _serialize_query(
    value: TargetTypeEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> TargetTypeEnum:
    return _from_query_text(el.text or "")
