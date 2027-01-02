"""Generated from Smithy shape ``com.amazonaws.fsx#FileSystemEndpoints``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.file_system_endpoint


class FileSystemEndpoints(TypedDict, closed=True):
    intercluster: NotRequired["capo_fsx.types.file_system_endpoint.FileSystemEndpoint"]
    """<p>An endpoint for managing your file system by setting up NetApp SnapMirror with other ONTAP systems.</p>"""
    management: NotRequired["capo_fsx.types.file_system_endpoint.FileSystemEndpoint"]
    """<p>An endpoint for managing your file system using the NetApp ONTAP CLI and NetApp ONTAP API.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FileSystemEndpoints:
    out: FileSystemEndpoints = {}  # type: ignore[typeddict-item]
    if data.get("Intercluster") is not None:
        import capo_fsx.types.file_system_endpoint

        out["intercluster"] = (
            capo_fsx.types.file_system_endpoint._deserialize_aws_json_1_1(
                data["Intercluster"]
            )
        )
    if data.get("Management") is not None:
        import capo_fsx.types.file_system_endpoint

        out["management"] = (
            capo_fsx.types.file_system_endpoint._deserialize_aws_json_1_1(
                data["Management"]
            )
        )
    return out
