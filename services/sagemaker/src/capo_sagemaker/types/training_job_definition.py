"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingJobDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.hyper_parameters
    import capo_sagemaker.types.input_data_config
    import capo_sagemaker.types.output_data_config
    import capo_sagemaker.types.resource_config
    import capo_sagemaker.types.stopping_condition
    import capo_sagemaker.types.training_input_mode


class TrainingJobDefinition(TypedDict, closed=True):
    training_input_mode: NotRequired[
        "capo_sagemaker.types.training_input_mode.TrainingInputMode"
    ]
    hyper_parameters: NotRequired[
        "capo_sagemaker.types.hyper_parameters.HyperParameters"
    ]
    """<p>The hyperparameters used for the training job.</p>"""
    input_data_config: NotRequired[
        "capo_sagemaker.types.input_data_config.InputDataConfig"
    ]
    """<p>An array of <code>Channel</code> objects, each of which specifies an input source.</p>"""
    output_data_config: NotRequired[
        "capo_sagemaker.types.output_data_config.OutputDataConfig"
    ]
    """<p>the path to the S3 bucket where you want to store model artifacts. SageMaker creates subfolders for the artifacts.</p>"""
    resource_config: NotRequired["capo_sagemaker.types.resource_config.ResourceConfig"]
    """<p>The resources, including the ML compute instances and ML storage volumes, to use for model training.</p>"""
    stopping_condition: NotRequired[
        "capo_sagemaker.types.stopping_condition.StoppingCondition"
    ]
    """<p>Specifies a limit to how long a model training job can run. It also specifies how long a managed Spot training job has to complete. When the job reaches the time limit, SageMaker ends the training job. Use this API to cap model training costs.</p> <p>To stop a job, SageMaker sends the algorithm the SIGTERM signal, which delays job termination for 120 seconds. Algorithms can use this 120-second window to save the model artifacts.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrainingJobDefinition) -> dict:
    out: dict = {}
    if "training_input_mode" in value:
        import capo_sagemaker.types.training_input_mode

        out["TrainingInputMode"] = (
            capo_sagemaker.types.training_input_mode._serialize_aws_json_1_1(
                value["training_input_mode"]
            )
        )
    if "hyper_parameters" in value:
        import capo_sagemaker.types.hyper_parameters

        out["HyperParameters"] = (
            capo_sagemaker.types.hyper_parameters._serialize_aws_json_1_1(
                value["hyper_parameters"]
            )
        )
    if "input_data_config" in value:
        import capo_sagemaker.types.input_data_config

        out["InputDataConfig"] = (
            capo_sagemaker.types.input_data_config._serialize_aws_json_1_1(
                value["input_data_config"]
            )
        )
    if "output_data_config" in value:
        import capo_sagemaker.types.output_data_config

        out["OutputDataConfig"] = (
            capo_sagemaker.types.output_data_config._serialize_aws_json_1_1(
                value["output_data_config"]
            )
        )
    if "resource_config" in value:
        import capo_sagemaker.types.resource_config

        out["ResourceConfig"] = (
            capo_sagemaker.types.resource_config._serialize_aws_json_1_1(
                value["resource_config"]
            )
        )
    if "stopping_condition" in value:
        import capo_sagemaker.types.stopping_condition

        out["StoppingCondition"] = (
            capo_sagemaker.types.stopping_condition._serialize_aws_json_1_1(
                value["stopping_condition"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> TrainingJobDefinition:
    out: TrainingJobDefinition = {}  # type: ignore[typeddict-item]
    if data.get("TrainingInputMode") is not None:
        import capo_sagemaker.types.training_input_mode

        out["training_input_mode"] = (
            capo_sagemaker.types.training_input_mode._deserialize_aws_json_1_1(
                data["TrainingInputMode"]
            )
        )
    if data.get("HyperParameters") is not None:
        import capo_sagemaker.types.hyper_parameters

        out["hyper_parameters"] = (
            capo_sagemaker.types.hyper_parameters._deserialize_aws_json_1_1(
                data["HyperParameters"]
            )
        )
    if data.get("InputDataConfig") is not None:
        import capo_sagemaker.types.input_data_config

        out["input_data_config"] = (
            capo_sagemaker.types.input_data_config._deserialize_aws_json_1_1(
                data["InputDataConfig"]
            )
        )
    if data.get("OutputDataConfig") is not None:
        import capo_sagemaker.types.output_data_config

        out["output_data_config"] = (
            capo_sagemaker.types.output_data_config._deserialize_aws_json_1_1(
                data["OutputDataConfig"]
            )
        )
    if data.get("ResourceConfig") is not None:
        import capo_sagemaker.types.resource_config

        out["resource_config"] = (
            capo_sagemaker.types.resource_config._deserialize_aws_json_1_1(
                data["ResourceConfig"]
            )
        )
    if data.get("StoppingCondition") is not None:
        import capo_sagemaker.types.stopping_condition

        out["stopping_condition"] = (
            capo_sagemaker.types.stopping_condition._deserialize_aws_json_1_1(
                data["StoppingCondition"]
            )
        )
    return out
