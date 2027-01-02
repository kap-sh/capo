"""Generated from Smithy shape ``com.amazonaws.fsx#OpenZFSNfsExports``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.open_zfs_nfs_export

OpenZFSNfsExports: TypeAlias = list[
    "capo_fsx.types.open_zfs_nfs_export.OpenZFSNfsExport"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpenZFSNfsExports) -> list:
    import capo_fsx.types.open_zfs_nfs_export

    out: list = []
    for item in value:
        out.append(capo_fsx.types.open_zfs_nfs_export._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> OpenZFSNfsExports:
    import capo_fsx.types.open_zfs_nfs_export

    out: OpenZFSNfsExports = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fsx.types.open_zfs_nfs_export._deserialize_aws_json_1_1(item))
    return out
