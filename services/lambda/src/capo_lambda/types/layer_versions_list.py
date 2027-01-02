"""Generated from Smithy shape ``com.amazonaws.lambda#LayerVersionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.layer_versions_list_item

LayerVersionsList: TypeAlias = list[
    "capo_lambda.types.layer_versions_list_item.LayerVersionsListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LayerVersionsList:
    import capo_lambda.types.layer_versions_list_item

    out: LayerVersionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lambda.types.layer_versions_list_item._deserialize_json(item))
    return out
