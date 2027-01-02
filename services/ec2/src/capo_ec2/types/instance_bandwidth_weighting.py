"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceBandwidthWeighting``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InstanceBandwidthWeighting: TypeAlias = Literal[
    "default",
    "vpc-1",
    "ebs-1",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: InstanceBandwidthWeighting) -> str:
    return value


def _from_ec2_query_text(text: str) -> InstanceBandwidthWeighting:
    return cast(InstanceBandwidthWeighting, text)


def _serialize_ec2_query(
    value: InstanceBandwidthWeighting, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> InstanceBandwidthWeighting:
    return _from_ec2_query_text(el.text or "")
