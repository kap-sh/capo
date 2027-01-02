"""Generated from Smithy shape ``com.amazonaws.workspaces#AssociationErrorCode``."""

from typing import Literal, TypeAlias, cast

AssociationErrorCode: TypeAlias = Literal[
    "ValidationError.InsufficientDiskSpace",
    "ValidationError.InsufficientMemory",
    "ValidationError.UnsupportedOperatingSystem",
    "DeploymentError.InternalServerError",
    "DeploymentError.WorkspaceUnreachable",
    "ValidationError.ApplicationOldVersionExists",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> AssociationErrorCode:
    return cast(AssociationErrorCode, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> AssociationErrorCode:
    return cast(AssociationErrorCode, data)
