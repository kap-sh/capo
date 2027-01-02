"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationTenancy``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityReservationTenancy: TypeAlias = Literal[
    "default",
    "dedicated",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: CapacityReservationTenancy) -> str:
    return value


def _from_ec2_query_text(text: str) -> CapacityReservationTenancy:
    return cast(CapacityReservationTenancy, text)


def _serialize_ec2_query(
    value: CapacityReservationTenancy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> CapacityReservationTenancy:
    return _from_ec2_query_text(el.text or "")
