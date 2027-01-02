"""Generated from Smithy shape ``com.amazonaws.sagemaker#ResourceType``."""

from typing import Literal, TypeAlias

ResourceType: TypeAlias = Literal[
    "TrainingJob",
    "Experiment",
    "ExperimentTrial",
    "ExperimentTrialComponent",
    "Endpoint",
    "Model",
    "ModelPackage",
    "ModelPackageGroup",
    "Pipeline",
    "PipelineExecution",
    "FeatureGroup",
    "FeatureMetadata",
    "Image",
    "ImageVersion",
    "Project",
    "HyperParameterTuningJob",
    "ModelCard",
    "PipelineVersion",
    "Job",
    "HubContent",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceType) -> str:
    return value
