"""Generated from Smithy shape ``com.amazonaws.comprehend#EntityRecognizerMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.entity_recognizer_evaluation_metrics
    import capo_comprehend.types.entity_recognizer_metadata_entity_types_list
    import capo_comprehend.types.integer


class EntityRecognizerMetadata(TypedDict, closed=True):
    number_of_trained_documents: NotRequired["capo_comprehend.types.integer.Integer"]
    """<p> The number of documents in the input data that were used to train the entity recognizer. Typically this is 80 to 90 percent of the input documents.</p>"""
    number_of_test_documents: NotRequired["capo_comprehend.types.integer.Integer"]
    """<p> The number of documents in the input data that were used to test the entity recognizer. Typically this is 10 to 20 percent of the input documents.</p>"""
    evaluation_metrics: NotRequired[
        "capo_comprehend.types.entity_recognizer_evaluation_metrics.EntityRecognizerEvaluationMetrics"
    ]
    """<p>Detailed information about the accuracy of an entity recognizer.</p>"""
    entity_types: NotRequired[
        "capo_comprehend.types.entity_recognizer_metadata_entity_types_list.EntityRecognizerMetadataEntityTypesList"
    ]
    """<p>Entity types from the metadata of an entity recognizer.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EntityRecognizerMetadata:
    out: EntityRecognizerMetadata = {}  # type: ignore[typeddict-item]
    if data.get("NumberOfTrainedDocuments") is not None:
        out["number_of_trained_documents"] = data["NumberOfTrainedDocuments"]
    if data.get("NumberOfTestDocuments") is not None:
        out["number_of_test_documents"] = data["NumberOfTestDocuments"]
    if data.get("EvaluationMetrics") is not None:
        import capo_comprehend.types.entity_recognizer_evaluation_metrics

        out["evaluation_metrics"] = (
            capo_comprehend.types.entity_recognizer_evaluation_metrics._deserialize_aws_json_1_1(
                data["EvaluationMetrics"]
            )
        )
    if data.get("EntityTypes") is not None:
        import capo_comprehend.types.entity_recognizer_metadata_entity_types_list

        out["entity_types"] = (
            capo_comprehend.types.entity_recognizer_metadata_entity_types_list._deserialize_aws_json_1_1(
                data["EntityTypes"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EntityRecognizerMetadata:
    out: EntityRecognizerMetadata = {}  # type: ignore[typeddict-item]
    if data.get("NumberOfTrainedDocuments") is not None:
        out["number_of_trained_documents"] = data["NumberOfTrainedDocuments"]
    if data.get("NumberOfTestDocuments") is not None:
        out["number_of_test_documents"] = data["NumberOfTestDocuments"]
    if data.get("EvaluationMetrics") is not None:
        import capo_comprehend.types.entity_recognizer_evaluation_metrics

        out["evaluation_metrics"] = (
            capo_comprehend.types.entity_recognizer_evaluation_metrics._deserialize_cbor(
                data["EvaluationMetrics"]
            )
        )
    if data.get("EntityTypes") is not None:
        import capo_comprehend.types.entity_recognizer_metadata_entity_types_list

        out["entity_types"] = (
            capo_comprehend.types.entity_recognizer_metadata_entity_types_list._deserialize_cbor(
                data["EntityTypes"]
            )
        )
    return out
