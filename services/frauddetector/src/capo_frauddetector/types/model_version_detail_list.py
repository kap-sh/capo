"""Generated from Smithy shape ``com.amazonaws.frauddetector#modelVersionDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.model_version_detail

modelVersionDetailList: TypeAlias = list[
    "capo_frauddetector.types.model_version_detail.ModelVersionDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> modelVersionDetailList:
    import capo_frauddetector.types.model_version_detail

    out: modelVersionDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.model_version_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out
