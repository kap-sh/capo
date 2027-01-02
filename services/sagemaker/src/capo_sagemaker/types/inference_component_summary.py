"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_arn
    import capo_sagemaker.types.endpoint_name
    import capo_sagemaker.types.inference_component_arn
    import capo_sagemaker.types.inference_component_name
    import capo_sagemaker.types.inference_component_status
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.variant_name


class InferenceComponentSummary(TypedDict, closed=True):
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the inference component was created.</p>"""
    inference_component_arn: NotRequired[
        "capo_sagemaker.types.inference_component_arn.InferenceComponentArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the inference component.</p>"""
    inference_component_name: NotRequired[
        "capo_sagemaker.types.inference_component_name.InferenceComponentName"
    ]
    """<p>The name of the inference component.</p>"""
    endpoint_arn: NotRequired["capo_sagemaker.types.endpoint_arn.EndpointArn"]
    """<p>The Amazon Resource Name (ARN) of the endpoint that hosts the inference component.</p>"""
    endpoint_name: NotRequired["capo_sagemaker.types.endpoint_name.EndpointName"]
    """<p>The name of the endpoint that hosts the inference component.</p>"""
    variant_name: NotRequired["capo_sagemaker.types.variant_name.VariantName"]
    """<p>The name of the production variant that hosts the inference component.</p>"""
    inference_component_status: NotRequired[
        "capo_sagemaker.types.inference_component_status.InferenceComponentStatus"
    ]
    """<p>The status of the inference component.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the inference component was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InferenceComponentSummary:
    out: InferenceComponentSummary = {}  # type: ignore[typeddict-item]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("InferenceComponentArn") is not None:
        out["inference_component_arn"] = data["InferenceComponentArn"]
    if data.get("InferenceComponentName") is not None:
        out["inference_component_name"] = data["InferenceComponentName"]
    if data.get("EndpointArn") is not None:
        out["endpoint_arn"] = data["EndpointArn"]
    if data.get("EndpointName") is not None:
        out["endpoint_name"] = data["EndpointName"]
    if data.get("VariantName") is not None:
        out["variant_name"] = data["VariantName"]
    if data.get("InferenceComponentStatus") is not None:
        import capo_sagemaker.types.inference_component_status

        out["inference_component_status"] = (
            capo_sagemaker.types.inference_component_status._deserialize_aws_json_1_1(
                data["InferenceComponentStatus"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    return out
