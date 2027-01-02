"""Generated from Smithy shape ``com.amazonaws.opensearch#PackageVersionHistoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.package_version_history

PackageVersionHistoryList: TypeAlias = list[
    "capo_opensearch.types.package_version_history.PackageVersionHistory"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PackageVersionHistoryList:
    import capo_opensearch.types.package_version_history

    out: PackageVersionHistoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearch.types.package_version_history._deserialize_json(item)
        )
    return out
