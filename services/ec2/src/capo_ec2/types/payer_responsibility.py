"""Generated from Smithy shape ``com.amazonaws.ec2#PayerResponsibility``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

PayerResponsibility: TypeAlias = Literal["ServiceOwner",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: PayerResponsibility) -> str:
    return value


def _from_ec2_query_text(text: str) -> PayerResponsibility:
    return cast(PayerResponsibility, text)


def _serialize_ec2_query(
    value: PayerResponsibility, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> PayerResponsibility:
    return _from_ec2_query_text(el.text or "")
