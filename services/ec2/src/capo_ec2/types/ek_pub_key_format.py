"""Generated from Smithy shape ``com.amazonaws.ec2#EkPubKeyFormat``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

EkPubKeyFormat: TypeAlias = Literal[
    "der",
    "tpmt",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: EkPubKeyFormat) -> str:
    return value


def _from_ec2_query_text(text: str) -> EkPubKeyFormat:
    return cast(EkPubKeyFormat, text)


def _serialize_ec2_query(
    value: EkPubKeyFormat, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> EkPubKeyFormat:
    return _from_ec2_query_text(el.text or "")
