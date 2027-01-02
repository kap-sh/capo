"""Generated from Smithy shape ``com.amazonaws.ec2#ApplyCancellationCharges``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ApplyCancellationCharges: TypeAlias = Literal["commitment-wind-down",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: ApplyCancellationCharges) -> str:
    return value


def _from_ec2_query_text(text: str) -> ApplyCancellationCharges:
    return cast(ApplyCancellationCharges, text)


def _serialize_ec2_query(
    value: ApplyCancellationCharges, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> ApplyCancellationCharges:
    return _from_ec2_query_text(el.text or "")
