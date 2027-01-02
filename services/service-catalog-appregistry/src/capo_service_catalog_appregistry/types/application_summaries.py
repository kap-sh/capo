"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ApplicationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.application_summary

ApplicationSummaries: TypeAlias = list[
    "capo_service_catalog_appregistry.types.application_summary.ApplicationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationSummaries:
    import capo_service_catalog_appregistry.types.application_summary

    out: ApplicationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog_appregistry.types.application_summary._deserialize_json(
                item
            )
        )
    return out
