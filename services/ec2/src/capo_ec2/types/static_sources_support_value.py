"""Generated from Smithy shape ``com.amazonaws.ec2#StaticSourcesSupportValue``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

StaticSourcesSupportValue: TypeAlias = Literal[
    "enable",
    "disable",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: StaticSourcesSupportValue) -> str:
    return value


def _from_ec2_query_text(text: str) -> StaticSourcesSupportValue:
    return cast(StaticSourcesSupportValue, text)


def _serialize_ec2_query(
    value: StaticSourcesSupportValue, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> StaticSourcesSupportValue:
    return _from_ec2_query_text(el.text or "")
