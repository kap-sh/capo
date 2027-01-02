"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#FaultCodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lookoutequipment.types.fault_code

FaultCodes: TypeAlias = list["capo_lookoutequipment.types.fault_code.FaultCode"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FaultCodes) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> FaultCodes:
    return [item for item in data if item is not None]
