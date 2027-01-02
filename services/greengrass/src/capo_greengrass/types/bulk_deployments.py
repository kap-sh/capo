"""Generated from Smithy shape ``com.amazonaws.greengrass#BulkDeployments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.bulk_deployment

BulkDeployments: TypeAlias = list[
    "capo_greengrass.types.bulk_deployment.BulkDeployment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BulkDeployments:
    import capo_greengrass.types.bulk_deployment

    out: BulkDeployments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrass.types.bulk_deployment._deserialize_json(item))
    return out
