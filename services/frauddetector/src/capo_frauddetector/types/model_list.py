"""Generated from Smithy shape ``com.amazonaws.frauddetector#modelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.model

modelList: TypeAlias = list["capo_frauddetector.types.model.Model"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> modelList:
    import capo_frauddetector.types.model

    out: modelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_frauddetector.types.model._deserialize_aws_json_1_1(item))
    return out
