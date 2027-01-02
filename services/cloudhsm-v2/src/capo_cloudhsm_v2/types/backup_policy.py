"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#BackupPolicy``."""

from typing import Literal, TypeAlias, cast

BackupPolicy: TypeAlias = Literal["DEFAULT",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> BackupPolicy:
    return cast(BackupPolicy, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> BackupPolicy:
    return cast(BackupPolicy, data)
