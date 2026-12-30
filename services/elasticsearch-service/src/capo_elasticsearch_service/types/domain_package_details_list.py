"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DomainPackageDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.domain_package_details

DomainPackageDetailsList: TypeAlias = list[
    "capo_elasticsearch_service.types.domain_package_details.DomainPackageDetails"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DomainPackageDetailsList:
    import capo_elasticsearch_service.types.domain_package_details

    out: DomainPackageDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.domain_package_details.deserialize_json(
                item
            )
        )
    return out
