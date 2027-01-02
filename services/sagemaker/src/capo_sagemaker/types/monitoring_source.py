"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringSource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_sagemaker.errors import DeserializationError, SerializationError
from capo_sagemaker.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_sagemaker.types.bedrock_model_source
    import capo_sagemaker.types.sage_maker_endpoint_source


class MonitoringSourceSageMakerEndpointMember(TypedDict, closed=True):
    SageMakerEndpoint: (
        "capo_sagemaker.types.sage_maker_endpoint_source.SageMakerEndpointSource"
    )


class MonitoringSourceBedrockModelMember(TypedDict, closed=True):
    BedrockModel: "capo_sagemaker.types.bedrock_model_source.BedrockModelSource"


MonitoringSource: TypeAlias = (
    MonitoringSourceSageMakerEndpointMember
    | MonitoringSourceBedrockModelMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MonitoringSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"MonitoringSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "SageMakerEndpoint" in value:
        import capo_sagemaker.types.sage_maker_endpoint_source

        return {
            "SageMakerEndpoint": capo_sagemaker.types.sage_maker_endpoint_source._serialize_aws_json_1_1(
                value["SageMakerEndpoint"]
            )
        }
    elif "BedrockModel" in value:
        import capo_sagemaker.types.bedrock_model_source

        return {
            "BedrockModel": capo_sagemaker.types.bedrock_model_source._serialize_aws_json_1_1(
                value["BedrockModel"]
            )
        }
    else:
        raise SerializationError("MonitoringSource: no variant present")


def _deserialize_aws_json_1_1(data: dict) -> MonitoringSource:
    if data.get("SageMakerEndpoint") is not None:
        import capo_sagemaker.types.sage_maker_endpoint_source

        return {
            "SageMakerEndpoint": capo_sagemaker.types.sage_maker_endpoint_source._deserialize_aws_json_1_1(
                data["SageMakerEndpoint"]
            )
        }
    elif data.get("BedrockModel") is not None:
        import capo_sagemaker.types.bedrock_model_source

        return {
            "BedrockModel": capo_sagemaker.types.bedrock_model_source._deserialize_aws_json_1_1(
                data["BedrockModel"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("MonitoringSource: no recognized variant key")
