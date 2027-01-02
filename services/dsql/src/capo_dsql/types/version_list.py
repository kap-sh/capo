"""Generated from Smithy shape ``com.amazonaws.dsql#VersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dsql.types.create_cluster_version_entry

VersionList: TypeAlias = list[
    "capo_dsql.types.create_cluster_version_entry.CreateClusterVersionEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: VersionList) -> list:
    import capo_dsql.types.create_cluster_version_entry

    out: list = []
    for item in value:
        out.append(capo_dsql.types.create_cluster_version_entry._serialize_json(item))
    return out
