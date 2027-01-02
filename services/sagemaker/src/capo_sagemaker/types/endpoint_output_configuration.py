"""Generated from Smithy shape ``com.amazonaws.sagemaker#EndpointOutputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.initial_instance_count
    import capo_sagemaker.types.production_variant_instance_type
    import capo_sagemaker.types.production_variant_serverless_config
    import capo_sagemaker.types.string


class EndpointOutputConfiguration(TypedDict, closed=True):
    endpoint_name: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The name of the endpoint made during a recommendation job.</p>"""
    variant_name: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The name of the production variant (deployed model) made during a recommendation job.</p>"""
    instance_type: NotRequired[
        "capo_sagemaker.types.production_variant_instance_type.ProductionVariantInstanceType"
    ]
    """<p>The instance type recommended by Amazon SageMaker Inference Recommender.</p>"""
    initial_instance_count: NotRequired[
        "capo_sagemaker.types.initial_instance_count.InitialInstanceCount"
    ]
    """<p>The number of instances recommended to launch initially.</p>"""
    serverless_config: NotRequired[
        "capo_sagemaker.types.production_variant_serverless_config.ProductionVariantServerlessConfig"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EndpointOutputConfiguration:
    out: EndpointOutputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EndpointName") is not None:
        out["endpoint_name"] = data["EndpointName"]
    if data.get("VariantName") is not None:
        out["variant_name"] = data["VariantName"]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.production_variant_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.production_variant_instance_type._deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    if data.get("InitialInstanceCount") is not None:
        out["initial_instance_count"] = data["InitialInstanceCount"]
    if data.get("ServerlessConfig") is not None:
        import capo_sagemaker.types.production_variant_serverless_config

        out["serverless_config"] = (
            capo_sagemaker.types.production_variant_serverless_config._deserialize_aws_json_1_1(
                data["ServerlessConfig"]
            )
        )
    return out
