"""Generated from Smithy shape ``com.amazonaws.greengrass#BulkDeploymentResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.bulk_deployment_result

BulkDeploymentResults: TypeAlias = list[
    "capo_greengrass.types.bulk_deployment_result.BulkDeploymentResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BulkDeploymentResults:
    import capo_greengrass.types.bulk_deployment_result

    out: BulkDeploymentResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrass.types.bulk_deployment_result._deserialize_json(item))
    return out
