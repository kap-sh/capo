"""Generated from Smithy shape ``com.amazonaws.ec2#HttpTokensState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

HttpTokensState: TypeAlias = Literal[
    "optional",
    "required",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: HttpTokensState) -> str:
    return value


def _from_ec2_query_text(text: str) -> HttpTokensState:
    return cast(HttpTokensState, text)


def _serialize_ec2_query(
    value: HttpTokensState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> HttpTokensState:
    return _from_ec2_query_text(el.text or "")
