"""Generated from Smithy shape ``com.amazonaws.ec2#TpmSupportValues``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TpmSupportValues: TypeAlias = Literal["v2.0",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: TpmSupportValues) -> str:
    return value


def _from_ec2_query_text(text: str) -> TpmSupportValues:
    return cast(TpmSupportValues, text)


def _serialize_ec2_query(
    value: TpmSupportValues, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> TpmSupportValues:
    return _from_ec2_query_text(el.text or "")
