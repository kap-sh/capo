"""Generated from Smithy shape ``com.amazonaws.transfer#SecondaryGids``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.posix_id

SecondaryGids: TypeAlias = list["capo_transfer.types.posix_id.PosixId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SecondaryGids) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SecondaryGids:
    return [item for item in data if item is not None]
