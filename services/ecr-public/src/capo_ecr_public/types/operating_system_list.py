"""Generated from Smithy shape ``com.amazonaws.ecrpublic#OperatingSystemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.operating_system

OperatingSystemList: TypeAlias = list[
    "capo_ecr_public.types.operating_system.OperatingSystem"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OperatingSystemList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> OperatingSystemList:
    return [item for item in data if item is not None]
