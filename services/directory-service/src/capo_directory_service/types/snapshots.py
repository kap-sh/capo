"""Generated from Smithy shape ``com.amazonaws.directoryservice#Snapshots``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.snapshot

Snapshots: TypeAlias = list["capo_directory_service.types.snapshot.Snapshot"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Snapshots:
    import capo_directory_service.types.snapshot

    out: Snapshots = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.snapshot._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Snapshots:
    import capo_directory_service.types.snapshot

    out: Snapshots = []
    for item in data:
        if item is None:
            continue
        out.append(capo_directory_service.types.snapshot._deserialize_cbor(item))
    return out
