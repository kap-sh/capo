"""Generated from Smithy shape ``com.amazonaws.frauddetector#ModelVersionDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.external_events_detail
    import capo_frauddetector.types.float_version_string
    import capo_frauddetector.types.fraud_detector_arn
    import capo_frauddetector.types.ingested_events_detail
    import capo_frauddetector.types.model_identifier
    import capo_frauddetector.types.model_type_enum
    import capo_frauddetector.types.string
    import capo_frauddetector.types.time
    import capo_frauddetector.types.training_data_schema
    import capo_frauddetector.types.training_data_source_enum
    import capo_frauddetector.types.training_result
    import capo_frauddetector.types.training_result_v2


class ModelVersionDetail(TypedDict, closed=True):
    model_id: NotRequired["capo_frauddetector.types.model_identifier.modelIdentifier"]
    """<p>The model ID.</p>"""
    model_type: NotRequired["capo_frauddetector.types.model_type_enum.ModelTypeEnum"]
    """<p>The model type.</p>"""
    model_version_number: NotRequired[
        "capo_frauddetector.types.float_version_string.floatVersionString"
    ]
    """<p>The model version number.</p>"""
    status: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The status of the model version.</p>"""
    training_data_source: NotRequired[
        "capo_frauddetector.types.training_data_source_enum.TrainingDataSourceEnum"
    ]
    """<p>The model version training data source.</p>"""
    training_data_schema: NotRequired[
        "capo_frauddetector.types.training_data_schema.TrainingDataSchema"
    ]
    """<p>The training data schema.</p>"""
    external_events_detail: NotRequired[
        "capo_frauddetector.types.external_events_detail.ExternalEventsDetail"
    ]
    """<p>The external events data details. This will be populated if the <code>trainingDataSource</code> for the model version is specified as <code>EXTERNAL_EVENTS</code>.</p>"""
    ingested_events_detail: NotRequired[
        "capo_frauddetector.types.ingested_events_detail.IngestedEventsDetail"
    ]
    """<p>The ingested events data details. This will be populated if the <code>trainingDataSource</code> for the model version is specified as <code>INGESTED_EVENTS</code>.</p>"""
    training_result: NotRequired[
        "capo_frauddetector.types.training_result.TrainingResult"
    ]
    """<p>The training results.</p>"""
    last_updated_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>The timestamp when the model was last updated.</p>"""
    created_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>The timestamp when the model was created.</p>"""
    arn: NotRequired["capo_frauddetector.types.fraud_detector_arn.fraudDetectorArn"]
    """<p>The model version ARN.</p>"""
    training_result_v2: NotRequired[
        "capo_frauddetector.types.training_result_v2.TrainingResultV2"
    ]
    """<p> The training result details. The details include the relative importance of the variables. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModelVersionDetail:
    out: ModelVersionDetail = {}  # type: ignore[typeddict-item]
    if data.get("modelId") is not None:
        out["model_id"] = data["modelId"]
    if data.get("modelType") is not None:
        import capo_frauddetector.types.model_type_enum

        out["model_type"] = (
            capo_frauddetector.types.model_type_enum._deserialize_aws_json_1_1(
                data["modelType"]
            )
        )
    if data.get("modelVersionNumber") is not None:
        out["model_version_number"] = data["modelVersionNumber"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("trainingDataSource") is not None:
        import capo_frauddetector.types.training_data_source_enum

        out["training_data_source"] = (
            capo_frauddetector.types.training_data_source_enum._deserialize_aws_json_1_1(
                data["trainingDataSource"]
            )
        )
    if data.get("trainingDataSchema") is not None:
        import capo_frauddetector.types.training_data_schema

        out["training_data_schema"] = (
            capo_frauddetector.types.training_data_schema._deserialize_aws_json_1_1(
                data["trainingDataSchema"]
            )
        )
    if data.get("externalEventsDetail") is not None:
        import capo_frauddetector.types.external_events_detail

        out["external_events_detail"] = (
            capo_frauddetector.types.external_events_detail._deserialize_aws_json_1_1(
                data["externalEventsDetail"]
            )
        )
    if data.get("ingestedEventsDetail") is not None:
        import capo_frauddetector.types.ingested_events_detail

        out["ingested_events_detail"] = (
            capo_frauddetector.types.ingested_events_detail._deserialize_aws_json_1_1(
                data["ingestedEventsDetail"]
            )
        )
    if data.get("trainingResult") is not None:
        import capo_frauddetector.types.training_result

        out["training_result"] = (
            capo_frauddetector.types.training_result._deserialize_aws_json_1_1(
                data["trainingResult"]
            )
        )
    if data.get("lastUpdatedTime") is not None:
        out["last_updated_time"] = data["lastUpdatedTime"]
    if data.get("createdTime") is not None:
        out["created_time"] = data["createdTime"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("trainingResultV2") is not None:
        import capo_frauddetector.types.training_result_v2

        out["training_result_v2"] = (
            capo_frauddetector.types.training_result_v2._deserialize_aws_json_1_1(
                data["trainingResultV2"]
            )
        )
    return out
