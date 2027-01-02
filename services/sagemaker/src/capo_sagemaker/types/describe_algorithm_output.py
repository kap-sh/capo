"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeAlgorithmOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.algorithm_arn
    import capo_sagemaker.types.algorithm_status
    import capo_sagemaker.types.algorithm_status_details
    import capo_sagemaker.types.algorithm_validation_specification
    import capo_sagemaker.types.certify_for_marketplace
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.entity_description
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.inference_specification
    import capo_sagemaker.types.product_id
    import capo_sagemaker.types.training_specification


class DescribeAlgorithmOutput(TypedDict, closed=True):
    algorithm_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the algorithm being described.</p>"""
    algorithm_arn: NotRequired["capo_sagemaker.types.algorithm_arn.AlgorithmArn"]
    """<p>The Amazon Resource Name (ARN) of the algorithm.</p>"""
    algorithm_description: NotRequired[
        "capo_sagemaker.types.entity_description.EntityDescription"
    ]
    """<p>A brief summary about the algorithm.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A timestamp specifying when the algorithm was created.</p>"""
    training_specification: NotRequired[
        "capo_sagemaker.types.training_specification.TrainingSpecification"
    ]
    """<p>Details about training jobs run by this algorithm.</p>"""
    inference_specification: NotRequired[
        "capo_sagemaker.types.inference_specification.InferenceSpecification"
    ]
    """<p>Details about inference jobs that the algorithm runs.</p>"""
    validation_specification: NotRequired[
        "capo_sagemaker.types.algorithm_validation_specification.AlgorithmValidationSpecification"
    ]
    """<p>Details about configurations for one or more training jobs that SageMaker runs to test the algorithm.</p>"""
    algorithm_status: NotRequired[
        "capo_sagemaker.types.algorithm_status.AlgorithmStatus"
    ]
    """<p>The current status of the algorithm.</p>"""
    algorithm_status_details: NotRequired[
        "capo_sagemaker.types.algorithm_status_details.AlgorithmStatusDetails"
    ]
    """<p>Details about the current status of the algorithm.</p>"""
    product_id: NotRequired["capo_sagemaker.types.product_id.ProductId"]
    """<p>The product identifier of the algorithm.</p>"""
    certify_for_marketplace: NotRequired[
        "capo_sagemaker.types.certify_for_marketplace.CertifyForMarketplace"
    ]
    """<p>Whether the algorithm is certified to be listed in Amazon Web Services Marketplace.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAlgorithmOutput:
    out: DescribeAlgorithmOutput = {}  # type: ignore[typeddict-item]
    if data.get("AlgorithmName") is not None:
        out["algorithm_name"] = data["AlgorithmName"]
    if data.get("AlgorithmArn") is not None:
        out["algorithm_arn"] = data["AlgorithmArn"]
    if data.get("AlgorithmDescription") is not None:
        out["algorithm_description"] = data["AlgorithmDescription"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("TrainingSpecification") is not None:
        import capo_sagemaker.types.training_specification

        out["training_specification"] = (
            capo_sagemaker.types.training_specification._deserialize_aws_json_1_1(
                data["TrainingSpecification"]
            )
        )
    if data.get("InferenceSpecification") is not None:
        import capo_sagemaker.types.inference_specification

        out["inference_specification"] = (
            capo_sagemaker.types.inference_specification._deserialize_aws_json_1_1(
                data["InferenceSpecification"]
            )
        )
    if data.get("ValidationSpecification") is not None:
        import capo_sagemaker.types.algorithm_validation_specification

        out["validation_specification"] = (
            capo_sagemaker.types.algorithm_validation_specification._deserialize_aws_json_1_1(
                data["ValidationSpecification"]
            )
        )
    if data.get("AlgorithmStatus") is not None:
        import capo_sagemaker.types.algorithm_status

        out["algorithm_status"] = (
            capo_sagemaker.types.algorithm_status._deserialize_aws_json_1_1(
                data["AlgorithmStatus"]
            )
        )
    if data.get("AlgorithmStatusDetails") is not None:
        import capo_sagemaker.types.algorithm_status_details

        out["algorithm_status_details"] = (
            capo_sagemaker.types.algorithm_status_details._deserialize_aws_json_1_1(
                data["AlgorithmStatusDetails"]
            )
        )
    if data.get("ProductId") is not None:
        out["product_id"] = data["ProductId"]
    if data.get("CertifyForMarketplace") is not None:
        out["certify_for_marketplace"] = data["CertifyForMarketplace"]
    return out
