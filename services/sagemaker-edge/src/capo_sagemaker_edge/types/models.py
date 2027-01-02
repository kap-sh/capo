"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#Models``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_edge.types.model

Models: TypeAlias = list["capo_sagemaker_edge.types.model.Model"]


# --- restJson1 ser/de ---
def _serialize_json(value: Models) -> list:
    import capo_sagemaker_edge.types.model

    out: list = []
    for item in value:
        out.append(capo_sagemaker_edge.types.model._serialize_json(item))
    return out
