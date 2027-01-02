"""Generated from Smithy shape ``com.amazonaws.greengrassv2#LambdaVolumeMount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.file_system_path
    import capo_greengrassv2.types.lambda_filesystem_permission
    import capo_greengrassv2.types.optional_boolean


class LambdaVolumeMount(TypedDict, closed=True):
    source_path: "capo_greengrassv2.types.file_system_path.FileSystemPath"
    """<p>The path to the physical volume in the file system.</p>"""
    destination_path: "capo_greengrassv2.types.file_system_path.FileSystemPath"
    """<p>The path to the logical volume in the file system.</p>"""
    permission: NotRequired[
        "capo_greengrassv2.types.lambda_filesystem_permission.LambdaFilesystemPermission"
    ]
    """<p>The permission to access the volume: read/only (<code>ro</code>) or read/write (<code>rw</code>).</p> <p>Default: <code>ro</code> </p>"""
    add_group_owner: NotRequired[
        "capo_greengrassv2.types.optional_boolean.OptionalBoolean"
    ]
    """<p>Whether or not to add the IoT Greengrass user group as an owner of the volume.</p> <p>Default: <code>false</code> </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LambdaVolumeMount) -> dict:
    out: dict = {}
    out["sourcePath"] = value["source_path"]
    out["destinationPath"] = value["destination_path"]
    if "permission" in value:
        import capo_greengrassv2.types.lambda_filesystem_permission

        out["permission"] = (
            capo_greengrassv2.types.lambda_filesystem_permission._serialize_json(
                value["permission"]
            )
        )
    if "add_group_owner" in value:
        out["addGroupOwner"] = value["add_group_owner"]
    return out
