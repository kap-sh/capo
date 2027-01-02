"""Generated from Smithy shape ``com.amazonaws.fsx#OpenZFSNfsExportOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.open_zfs_nfs_export_option

OpenZFSNfsExportOptions: TypeAlias = list[
    "capo_fsx.types.open_zfs_nfs_export_option.OpenZFSNfsExportOption"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpenZFSNfsExportOptions) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> OpenZFSNfsExportOptions:
    return [item for item in data if item is not None]
