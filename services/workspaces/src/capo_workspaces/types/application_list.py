"""Generated from Smithy shape ``com.amazonaws.workspaces#ApplicationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.application

ApplicationList: TypeAlias = list["capo_workspaces.types.application.Application"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplicationList) -> list:
    import capo_workspaces.types.application

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.application._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ApplicationList) -> list:
    import capo_workspaces.types.application

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.application._serialize_cbor(item))
    return out
