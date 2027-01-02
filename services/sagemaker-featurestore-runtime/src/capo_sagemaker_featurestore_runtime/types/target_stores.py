"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#TargetStores``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_featurestore_runtime.types.target_store

TargetStores: TypeAlias = list[
    "capo_sagemaker_featurestore_runtime.types.target_store.TargetStore"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TargetStores) -> list:
    import capo_sagemaker_featurestore_runtime.types.target_store

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker_featurestore_runtime.types.target_store._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> TargetStores:
    import capo_sagemaker_featurestore_runtime.types.target_store

    out: TargetStores = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker_featurestore_runtime.types.target_store._deserialize_json(
                item
            )
        )
    return out
