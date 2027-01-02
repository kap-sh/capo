"""Generated from Smithy shape ``com.amazonaws.glue#CatalogDiscoveryErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.catalog_discovery_error

CatalogDiscoveryErrors: TypeAlias = list[
    "capo_glue.types.catalog_discovery_error.CatalogDiscoveryError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CatalogDiscoveryErrors:
    import capo_glue.types.catalog_discovery_error

    out: CatalogDiscoveryErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.catalog_discovery_error._deserialize_aws_json_1_1(item)
        )
    return out
