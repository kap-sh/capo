"""Generated from Smithy shape ``com.amazonaws.ec2#ImageAttributeName``."""

from typing import Literal, TypeAlias

ImageAttributeName: TypeAlias = Literal[
    "description",
    "kernel",
    "ramdisk",
    "launchPermission",
    "productCodes",
    "blockDeviceMapping",
    "sriovNetSupport",
    "bootMode",
    "tpmSupport",
    "uefiData",
    "lastLaunchedTime",
    "imdsSupport",
    "deregistrationProtection",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: ImageAttributeName) -> str:
    return value


def serialize_ec2_query(
    value: ImageAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
