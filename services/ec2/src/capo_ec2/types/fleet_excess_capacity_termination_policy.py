"""Generated from Smithy shape ``com.amazonaws.ec2#FleetExcessCapacityTerminationPolicy``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FleetExcessCapacityTerminationPolicy: TypeAlias = Literal[
    "no-termination",
    "termination",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: FleetExcessCapacityTerminationPolicy) -> str:
    return value


def _from_ec2_query_text(text: str) -> FleetExcessCapacityTerminationPolicy:
    return cast(FleetExcessCapacityTerminationPolicy, text)


def _serialize_ec2_query(
    value: FleetExcessCapacityTerminationPolicy,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> FleetExcessCapacityTerminationPolicy:
    return _from_ec2_query_text(el.text or "")
