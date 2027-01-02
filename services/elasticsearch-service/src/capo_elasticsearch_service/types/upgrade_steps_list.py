"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#UpgradeStepsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.upgrade_step_item

UpgradeStepsList: TypeAlias = list[
    "capo_elasticsearch_service.types.upgrade_step_item.UpgradeStepItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UpgradeStepsList:
    import capo_elasticsearch_service.types.upgrade_step_item

    out: UpgradeStepsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.upgrade_step_item._deserialize_json(item)
        )
    return out
