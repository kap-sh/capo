"""Generated from Smithy shape ``com.amazonaws.sagemaker#SourceAlgorithmList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.source_algorithm

SourceAlgorithmList: TypeAlias = list[
    "capo_sagemaker.types.source_algorithm.SourceAlgorithm"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SourceAlgorithmList) -> list:
    import capo_sagemaker.types.source_algorithm

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.source_algorithm._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> SourceAlgorithmList:
    import capo_sagemaker.types.source_algorithm

    out: SourceAlgorithmList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.source_algorithm._deserialize_aws_json_1_1(item)
        )
    return out
