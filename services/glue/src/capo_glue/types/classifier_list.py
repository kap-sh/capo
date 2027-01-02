"""Generated from Smithy shape ``com.amazonaws.glue#ClassifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.classifier

ClassifierList: TypeAlias = list["capo_glue.types.classifier.Classifier"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ClassifierList:
    import capo_glue.types.classifier

    out: ClassifierList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.classifier._deserialize_aws_json_1_1(item))
    return out
