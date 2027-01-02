"""Generated from Smithy shape ``com.amazonaws.forecast#DescribePredictorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn
    import capo_forecast.types.arn_list
    import capo_forecast.types.auto_ml_override_strategy
    import capo_forecast.types.boolean
    import capo_forecast.types.encryption_config
    import capo_forecast.types.evaluation_parameters
    import capo_forecast.types.featurization_config
    import capo_forecast.types.forecast_types
    import capo_forecast.types.hyper_parameter_tuning_job_config
    import capo_forecast.types.input_data_config
    import capo_forecast.types.integer
    import capo_forecast.types.long
    import capo_forecast.types.message
    import capo_forecast.types.name
    import capo_forecast.types.optimization_metric
    import capo_forecast.types.predictor_execution_details
    import capo_forecast.types.status
    import capo_forecast.types.timestamp
    import capo_forecast.types.training_parameters


class DescribePredictorResponse(TypedDict, closed=True):
    predictor_arn: NotRequired["capo_forecast.types.name.Name"]
    """<p>The ARN of the predictor.</p>"""
    predictor_name: NotRequired["capo_forecast.types.name.Name"]
    """<p>The name of the predictor.</p>"""
    algorithm_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the algorithm used for model training.</p>"""
    auto_ml_algorithm_arns: NotRequired["capo_forecast.types.arn_list.ArnList"]
    """<p>When <code>PerformAutoML</code> is specified, the ARN of the chosen algorithm.</p>"""
    forecast_horizon: NotRequired["capo_forecast.types.integer.Integer"]
    """<p>The number of time-steps of the forecast. The forecast horizon is also called the prediction length.</p>"""
    forecast_types: NotRequired["capo_forecast.types.forecast_types.ForecastTypes"]
    """<p>The forecast types used during predictor training. Default value is <code>["0.1","0.5","0.9"]</code> </p>"""
    perform_auto_ml: NotRequired["capo_forecast.types.boolean.Boolean"]
    """<p>Whether the predictor is set to perform AutoML.</p>"""
    auto_ml_override_strategy: NotRequired[
        "capo_forecast.types.auto_ml_override_strategy.AutoMLOverrideStrategy"
    ]
    """<note> <p> The <code>LatencyOptimized</code> AutoML override strategy is only available in private beta. Contact Amazon Web Services Support or your account manager to learn more about access privileges. </p> </note> <p>The AutoML strategy used to train the predictor. Unless <code>LatencyOptimized</code> is specified, the AutoML strategy optimizes predictor accuracy.</p> <p>This parameter is only valid for predictors trained using AutoML.</p>"""
    perform_hpo: NotRequired["capo_forecast.types.boolean.Boolean"]
    """<p>Whether the predictor is set to perform hyperparameter optimization (HPO).</p>"""
    training_parameters: NotRequired[
        "capo_forecast.types.training_parameters.TrainingParameters"
    ]
    """<p>The default training parameters or overrides selected during model training. When running AutoML or choosing HPO with CNN-QR or DeepAR+, the optimized values for the chosen hyperparameters are returned. For more information, see <a>aws-forecast-choosing-recipes</a>.</p>"""
    evaluation_parameters: NotRequired[
        "capo_forecast.types.evaluation_parameters.EvaluationParameters"
    ]
    """<p>Used to override the default evaluation parameters of the specified algorithm. Amazon Forecast evaluates a predictor by splitting a dataset into training data and testing data. The evaluation parameters define how to perform the split and the number of iterations.</p>"""
    hpo_config: NotRequired[
        "capo_forecast.types.hyper_parameter_tuning_job_config.HyperParameterTuningJobConfig"
    ]
    """<p>The hyperparameter override values for the algorithm.</p>"""
    input_data_config: NotRequired[
        "capo_forecast.types.input_data_config.InputDataConfig"
    ]
    """<p>Describes the dataset group that contains the data to use to train the predictor.</p>"""
    featurization_config: NotRequired[
        "capo_forecast.types.featurization_config.FeaturizationConfig"
    ]
    """<p>The featurization configuration.</p>"""
    encryption_config: NotRequired[
        "capo_forecast.types.encryption_config.EncryptionConfig"
    ]
    """<p>An Key Management Service (KMS) key and the Identity and Access Management (IAM) role that Amazon Forecast can assume to access the key.</p>"""
    predictor_execution_details: NotRequired[
        "capo_forecast.types.predictor_execution_details.PredictorExecutionDetails"
    ]
    """<p>Details on the the status and results of the backtests performed to evaluate the accuracy of the predictor. You specify the number of backtests to perform when you call the operation.</p>"""
    estimated_time_remaining_in_minutes: NotRequired["capo_forecast.types.long.Long"]
    """<p>The estimated time remaining in minutes for the predictor training job to complete.</p>"""
    is_auto_predictor: NotRequired["capo_forecast.types.boolean.Boolean"]
    """<p>Whether the predictor was created with <a>CreateAutoPredictor</a>.</p>"""
    dataset_import_job_arns: NotRequired["capo_forecast.types.arn_list.ArnList"]
    """<p>An array of the ARNs of the dataset import jobs used to import training data for the predictor.</p>"""
    status: NotRequired["capo_forecast.types.status.Status"]
    """<p>The status of the predictor. States include:</p> <ul> <li> <p> <code>ACTIVE</code> </p> </li> <li> <p> <code>CREATE_PENDING</code>, <code>CREATE_IN_PROGRESS</code>, <code>CREATE_FAILED</code> </p> </li> <li> <p> <code>DELETE_PENDING</code>, <code>DELETE_IN_PROGRESS</code>, <code>DELETE_FAILED</code> </p> </li> <li> <p> <code>CREATE_STOPPING</code>, <code>CREATE_STOPPED</code> </p> </li> </ul> <note> <p>The <code>Status</code> of the predictor must be <code>ACTIVE</code> before you can use the predictor to create a forecast.</p> </note>"""
    message: NotRequired["capo_forecast.types.message.Message"]
    """<p>If an error occurred, an informational message about the error.</p>"""
    creation_time: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>When the model training task was created.</p>"""
    last_modification_time: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>The last time the resource was modified. The timestamp depends on the status of the job:</p> <ul> <li> <p> <code>CREATE_PENDING</code> - The <code>CreationTime</code>.</p> </li> <li> <p> <code>CREATE_IN_PROGRESS</code> - The current timestamp.</p> </li> <li> <p> <code>CREATE_STOPPING</code> - The current timestamp.</p> </li> <li> <p> <code>CREATE_STOPPED</code> - When the job stopped.</p> </li> <li> <p> <code>ACTIVE</code> or <code>CREATE_FAILED</code> - When the job finished or failed.</p> </li> </ul>"""
    optimization_metric: NotRequired[
        "capo_forecast.types.optimization_metric.OptimizationMetric"
    ]
    """<p>The accuracy metric used to optimize the predictor.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribePredictorResponse:
    out: DescribePredictorResponse = {}  # type: ignore[typeddict-item]
    if data.get("PredictorArn") is not None:
        out["predictor_arn"] = data["PredictorArn"]
    if data.get("PredictorName") is not None:
        out["predictor_name"] = data["PredictorName"]
    if data.get("AlgorithmArn") is not None:
        out["algorithm_arn"] = data["AlgorithmArn"]
    if data.get("AutoMLAlgorithmArns") is not None:
        import capo_forecast.types.arn_list

        out["auto_ml_algorithm_arns"] = (
            capo_forecast.types.arn_list._deserialize_aws_json_1_1(
                data["AutoMLAlgorithmArns"]
            )
        )
    if data.get("ForecastHorizon") is not None:
        out["forecast_horizon"] = data["ForecastHorizon"]
    if data.get("ForecastTypes") is not None:
        import capo_forecast.types.forecast_types

        out["forecast_types"] = (
            capo_forecast.types.forecast_types._deserialize_aws_json_1_1(
                data["ForecastTypes"]
            )
        )
    if data.get("PerformAutoML") is not None:
        out["perform_auto_ml"] = data["PerformAutoML"]
    if data.get("AutoMLOverrideStrategy") is not None:
        import capo_forecast.types.auto_ml_override_strategy

        out["auto_ml_override_strategy"] = (
            capo_forecast.types.auto_ml_override_strategy._deserialize_aws_json_1_1(
                data["AutoMLOverrideStrategy"]
            )
        )
    if data.get("PerformHPO") is not None:
        out["perform_hpo"] = data["PerformHPO"]
    if data.get("TrainingParameters") is not None:
        import capo_forecast.types.training_parameters

        out["training_parameters"] = (
            capo_forecast.types.training_parameters._deserialize_aws_json_1_1(
                data["TrainingParameters"]
            )
        )
    if data.get("EvaluationParameters") is not None:
        import capo_forecast.types.evaluation_parameters

        out["evaluation_parameters"] = (
            capo_forecast.types.evaluation_parameters._deserialize_aws_json_1_1(
                data["EvaluationParameters"]
            )
        )
    if data.get("HPOConfig") is not None:
        import capo_forecast.types.hyper_parameter_tuning_job_config

        out["hpo_config"] = (
            capo_forecast.types.hyper_parameter_tuning_job_config._deserialize_aws_json_1_1(
                data["HPOConfig"]
            )
        )
    if data.get("InputDataConfig") is not None:
        import capo_forecast.types.input_data_config

        out["input_data_config"] = (
            capo_forecast.types.input_data_config._deserialize_aws_json_1_1(
                data["InputDataConfig"]
            )
        )
    if data.get("FeaturizationConfig") is not None:
        import capo_forecast.types.featurization_config

        out["featurization_config"] = (
            capo_forecast.types.featurization_config._deserialize_aws_json_1_1(
                data["FeaturizationConfig"]
            )
        )
    if data.get("EncryptionConfig") is not None:
        import capo_forecast.types.encryption_config

        out["encryption_config"] = (
            capo_forecast.types.encryption_config._deserialize_aws_json_1_1(
                data["EncryptionConfig"]
            )
        )
    if data.get("PredictorExecutionDetails") is not None:
        import capo_forecast.types.predictor_execution_details

        out["predictor_execution_details"] = (
            capo_forecast.types.predictor_execution_details._deserialize_aws_json_1_1(
                data["PredictorExecutionDetails"]
            )
        )
    if data.get("EstimatedTimeRemainingInMinutes") is not None:
        out["estimated_time_remaining_in_minutes"] = data[
            "EstimatedTimeRemainingInMinutes"
        ]
    if data.get("IsAutoPredictor") is not None:
        out["is_auto_predictor"] = data["IsAutoPredictor"]
    if data.get("DatasetImportJobArns") is not None:
        import capo_forecast.types.arn_list

        out["dataset_import_job_arns"] = (
            capo_forecast.types.arn_list._deserialize_aws_json_1_1(
                data["DatasetImportJobArns"]
            )
        )
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("CreationTime") is not None:
        import capo_forecast.types.timestamp

        out["creation_time"] = capo_forecast.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModificationTime") is not None:
        import capo_forecast.types.timestamp

        out["last_modification_time"] = (
            capo_forecast.types.timestamp._deserialize_aws_json_1_1(
                data["LastModificationTime"]
            )
        )
    if data.get("OptimizationMetric") is not None:
        import capo_forecast.types.optimization_metric

        out["optimization_metric"] = (
            capo_forecast.types.optimization_metric._deserialize_aws_json_1_1(
                data["OptimizationMetric"]
            )
        )
    return out
