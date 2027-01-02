"""Generated from Smithy shape ``com.amazonaws.ec2#AmdSevSnp``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AmdSevSnp: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: AmdSevSnp) -> str:
    return value


def _from_ec2_query_text(text: str) -> AmdSevSnp:
    return cast(AmdSevSnp, text)


def _serialize_ec2_query(
    value: AmdSevSnp, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> AmdSevSnp:
    return _from_ec2_query_text(el.text or "")
