"""Generated from Smithy shape ``com.amazonaws.dsql#VersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dsql.types.create_cluster_version_entry

VersionList: TypeAlias = list[
    "capo_dsql.types.create_cluster_version_entry.CreateClusterVersionEntry"
]


# --- restJson1 ser/de ---
def serialize_json(value: VersionList) -> list:
    import capo_dsql.types.create_cluster_version_entry

    out: list = []
    for item in value:
        out.append(capo_dsql.types.create_cluster_version_entry.serialize_json(item))
    return out


def deserialize_json(data: list) -> VersionList:
    import capo_dsql.types.create_cluster_version_entry

    out: VersionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dsql.types.create_cluster_version_entry.deserialize_json(item))
    return out
