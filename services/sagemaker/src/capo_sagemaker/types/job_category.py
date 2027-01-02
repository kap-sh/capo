"""Generated from Smithy shape ``com.amazonaws.sagemaker#JobCategory``."""

from typing import Literal, TypeAlias, cast

JobCategory: TypeAlias = Literal[
    "AgentRFT",
    "SyntheticDataGeneration",
    "DataQualityEvaluation",
    "AgentRFTEvaluation",
    "GenAIEvaluation",
    "GapAnalysis",
    "DataTransformation",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: JobCategory) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> JobCategory:
    return cast(JobCategory, data)
