"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#PackageVersionHistoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.package_version_history

PackageVersionHistoryList: TypeAlias = list[
    "capo_elasticsearch_service.types.package_version_history.PackageVersionHistory"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> PackageVersionHistoryList:
    import capo_elasticsearch_service.types.package_version_history

    out: PackageVersionHistoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.package_version_history.deserialize_json(
                item
            )
        )
    return out
