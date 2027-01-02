"""Generated from Smithy shape ``com.amazonaws.dsql#EarlyAccessFeatureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dsql.types.early_access_feature

EarlyAccessFeatureList: TypeAlias = list[
    "capo_dsql.types.early_access_feature.EarlyAccessFeature"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EarlyAccessFeatureList) -> list:
    return list(value)


def _deserialize_json(data: list) -> EarlyAccessFeatureList:
    return [item for item in data if item is not None]
