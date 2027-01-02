"""Generated from Smithy shape ``com.amazonaws.frauddetector#ExternalModel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.fraud_detector_arn
    import capo_frauddetector.types.model_endpoint_status
    import capo_frauddetector.types.model_input_configuration
    import capo_frauddetector.types.model_output_configuration
    import capo_frauddetector.types.model_source
    import capo_frauddetector.types.string
    import capo_frauddetector.types.time


class ExternalModel(TypedDict, closed=True):
    model_endpoint: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The Amazon SageMaker model endpoints.</p>"""
    model_source: NotRequired["capo_frauddetector.types.model_source.ModelSource"]
    """<p>The source of the model.</p>"""
    invoke_model_endpoint_role_arn: NotRequired[
        "capo_frauddetector.types.string.string"
    ]
    """<p>The role used to invoke the model. </p>"""
    input_configuration: NotRequired[
        "capo_frauddetector.types.model_input_configuration.ModelInputConfiguration"
    ]
    """<p>The input configuration.</p>"""
    output_configuration: NotRequired[
        "capo_frauddetector.types.model_output_configuration.ModelOutputConfiguration"
    ]
    """<p>The output configuration.</p>"""
    model_endpoint_status: NotRequired[
        "capo_frauddetector.types.model_endpoint_status.ModelEndpointStatus"
    ]
    """<p>The Amazon Fraud Detector status for the external model endpoint</p>"""
    last_updated_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>Timestamp of when the model was last updated.</p>"""
    created_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>Timestamp of when the model was last created.</p>"""
    arn: NotRequired["capo_frauddetector.types.fraud_detector_arn.fraudDetectorArn"]
    """<p>The model ARN.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExternalModel:
    out: ExternalModel = {}  # type: ignore[typeddict-item]
    if data.get("modelEndpoint") is not None:
        out["model_endpoint"] = data["modelEndpoint"]
    if data.get("modelSource") is not None:
        import capo_frauddetector.types.model_source

        out["model_source"] = (
            capo_frauddetector.types.model_source._deserialize_aws_json_1_1(
                data["modelSource"]
            )
        )
    if data.get("invokeModelEndpointRoleArn") is not None:
        out["invoke_model_endpoint_role_arn"] = data["invokeModelEndpointRoleArn"]
    if data.get("inputConfiguration") is not None:
        import capo_frauddetector.types.model_input_configuration

        out["input_configuration"] = (
            capo_frauddetector.types.model_input_configuration._deserialize_aws_json_1_1(
                data["inputConfiguration"]
            )
        )
    if data.get("outputConfiguration") is not None:
        import capo_frauddetector.types.model_output_configuration

        out["output_configuration"] = (
            capo_frauddetector.types.model_output_configuration._deserialize_aws_json_1_1(
                data["outputConfiguration"]
            )
        )
    if data.get("modelEndpointStatus") is not None:
        import capo_frauddetector.types.model_endpoint_status

        out["model_endpoint_status"] = (
            capo_frauddetector.types.model_endpoint_status._deserialize_aws_json_1_1(
                data["modelEndpointStatus"]
            )
        )
    if data.get("lastUpdatedTime") is not None:
        out["last_updated_time"] = data["lastUpdatedTime"]
    if data.get("createdTime") is not None:
        out["created_time"] = data["createdTime"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
