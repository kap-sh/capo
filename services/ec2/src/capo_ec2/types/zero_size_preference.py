"""Generated from Smithy shape ``com.amazonaws.ec2#ZeroSizePreference``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ZeroSizePreference: TypeAlias = Literal[
    "retain",
    "default",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: ZeroSizePreference) -> str:
    return value


def _from_ec2_query_text(text: str) -> ZeroSizePreference:
    return cast(ZeroSizePreference, text)


def _serialize_ec2_query(
    value: ZeroSizePreference, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> ZeroSizePreference:
    return _from_ec2_query_text(el.text or "")
