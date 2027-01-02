"""Generated from Smithy shape ``com.amazonaws.iotsecuretunneling#ServiceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsecuretunneling.types.service

ServiceList: TypeAlias = list["capo_iotsecuretunneling.types.service.Service"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ServiceList:
    return [item for item in data if item is not None]
