"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceImageIngestionProcess``."""

from typing import Literal, TypeAlias

WorkspaceImageIngestionProcess: TypeAlias = Literal[
    "BYOL_REGULAR",
    "BYOL_GRAPHICS",
    "BYOL_GRAPHICSPRO",
    "BYOL_GRAPHICS_G4DN",
    "BYOL_REGULAR_WSP",
    "BYOL_GRAPHICS_G4DN_WSP",
    "BYOL_REGULAR_BYOP",
    "BYOL_GRAPHICS_G4DN_BYOP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkspaceImageIngestionProcess) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WorkspaceImageIngestionProcess) -> str:
    return value
