"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceAttributeName``."""

from typing import Literal, TypeAlias

InstanceAttributeName: TypeAlias = Literal[
    "instanceType",
    "kernel",
    "ramdisk",
    "userData",
    "disableApiTermination",
    "instanceInitiatedShutdownBehavior",
    "rootDeviceName",
    "blockDeviceMapping",
    "productCodes",
    "sourceDestCheck",
    "groupSet",
    "ebsOptimized",
    "sriovNetSupport",
    "enaSupport",
    "enclaveOptions",
    "disableApiStop",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: InstanceAttributeName) -> str:
    return value


def _serialize_ec2_query(
    value: InstanceAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
