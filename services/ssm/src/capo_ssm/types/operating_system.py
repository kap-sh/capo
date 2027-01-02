"""Generated from Smithy shape ``com.amazonaws.ssm#OperatingSystem``."""

from typing import Literal, TypeAlias, cast

OperatingSystem: TypeAlias = Literal[
    "WINDOWS",
    "AMAZON_LINUX",
    "AMAZON_LINUX_2",
    "AMAZON_LINUX_2022",
    "UBUNTU",
    "REDHAT_ENTERPRISE_LINUX",
    "SUSE",
    "CENTOS",
    "ORACLE_LINUX",
    "DEBIAN",
    "MACOS",
    "RASPBIAN",
    "ROCKY_LINUX",
    "ALMA_LINUX",
    "AMAZON_LINUX_2023",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OperatingSystem) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> OperatingSystem:
    return cast(OperatingSystem, data)
