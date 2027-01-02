"""Generated from Smithy shape ``com.amazonaws.fsx#PeerAddresses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.ip_address

PeerAddresses: TypeAlias = list["capo_fsx.types.ip_address.IpAddress"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PeerAddresses) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> PeerAddresses:
    return [item for item in data if item is not None]
