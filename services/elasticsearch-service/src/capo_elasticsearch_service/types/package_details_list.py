"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#PackageDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.package_details

PackageDetailsList: TypeAlias = list[
    "capo_elasticsearch_service.types.package_details.PackageDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PackageDetailsList:
    import capo_elasticsearch_service.types.package_details

    out: PackageDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.package_details._deserialize_json(item)
        )
    return out
