"""Generated from Smithy shape ``com.amazonaws.sagemakermetrics#XAxisValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_metrics.types.long

XAxisValues: TypeAlias = list["capo_sagemaker_metrics.types.long.Long"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> XAxisValues:
    return [item for item in data if item is not None]
