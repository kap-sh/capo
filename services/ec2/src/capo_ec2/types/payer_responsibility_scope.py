"""Generated from Smithy shape ``com.amazonaws.ec2#PayerResponsibilityScope``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

PayerResponsibilityScope: TypeAlias = Literal[
    "vpc-endpoint-charges",
    "resource-gateway-charges",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: PayerResponsibilityScope) -> str:
    return value


def _from_ec2_query_text(text: str) -> PayerResponsibilityScope:
    return cast(PayerResponsibilityScope, text)


def _serialize_ec2_query(
    value: PayerResponsibilityScope, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> PayerResponsibilityScope:
    return _from_ec2_query_text(el.text or "")
