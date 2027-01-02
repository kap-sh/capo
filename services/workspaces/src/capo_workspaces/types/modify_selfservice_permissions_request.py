"""Generated from Smithy shape ``com.amazonaws.workspaces#ModifySelfservicePermissionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.directory_id
    import capo_workspaces.types.selfservice_permissions


class ModifySelfservicePermissionsRequest(TypedDict, closed=True):
    resource_id: "capo_workspaces.types.directory_id.DirectoryId"
    """<p>The identifier of the directory.</p>"""
    selfservice_permissions: (
        "capo_workspaces.types.selfservice_permissions.SelfservicePermissions"
    )
    """<p>The permissions to enable or disable self-service capabilities.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModifySelfservicePermissionsRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_workspaces.types.selfservice_permissions

    out["SelfservicePermissions"] = (
        capo_workspaces.types.selfservice_permissions._serialize_aws_json_1_1(
            value["selfservice_permissions"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ModifySelfservicePermissionsRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_workspaces.types.selfservice_permissions

    out["SelfservicePermissions"] = (
        capo_workspaces.types.selfservice_permissions._serialize_cbor(
            value["selfservice_permissions"]
        )
    )
    return out
