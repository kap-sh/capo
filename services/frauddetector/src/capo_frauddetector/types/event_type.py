"""Generated from Smithy shape ``com.amazonaws.frauddetector#EventType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.description
    import capo_frauddetector.types.event_ingestion
    import capo_frauddetector.types.event_orchestration
    import capo_frauddetector.types.fraud_detector_arn
    import capo_frauddetector.types.ingested_event_statistics
    import capo_frauddetector.types.list_of_strings
    import capo_frauddetector.types.non_empty_list_of_strings
    import capo_frauddetector.types.string
    import capo_frauddetector.types.time


class EventType(TypedDict, closed=True):
    name: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The event type name.</p>"""
    description: NotRequired["capo_frauddetector.types.description.description"]
    """<p>The event type description.</p>"""
    event_variables: NotRequired[
        "capo_frauddetector.types.list_of_strings.ListOfStrings"
    ]
    """<p>The event type event variables.</p>"""
    labels: NotRequired["capo_frauddetector.types.list_of_strings.ListOfStrings"]
    """<p>The event type labels.</p>"""
    entity_types: NotRequired[
        "capo_frauddetector.types.non_empty_list_of_strings.NonEmptyListOfStrings"
    ]
    """<p>The event type entity types.</p>"""
    event_ingestion: NotRequired[
        "capo_frauddetector.types.event_ingestion.EventIngestion"
    ]
    """<p>If <code>Enabled</code>, Amazon Fraud Detector stores event data when you generate a prediction and uses that data to update calculated variables in near real-time. Amazon Fraud Detector uses this data, known as <code>INGESTED_EVENTS</code>, to train your model and improve fraud predictions.</p>"""
    ingested_event_statistics: NotRequired[
        "capo_frauddetector.types.ingested_event_statistics.IngestedEventStatistics"
    ]
    """<p>Data about the stored events.</p>"""
    last_updated_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>Timestamp of when the event type was last updated.</p>"""
    created_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>Timestamp of when the event type was created.</p>"""
    arn: NotRequired["capo_frauddetector.types.fraud_detector_arn.fraudDetectorArn"]
    """<p>The entity type ARN.</p>"""
    event_orchestration: NotRequired[
        "capo_frauddetector.types.event_orchestration.EventOrchestration"
    ]
    """<p>The event orchestration status. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EventType:
    out: EventType = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("eventVariables") is not None:
        import capo_frauddetector.types.list_of_strings

        out["event_variables"] = (
            capo_frauddetector.types.list_of_strings._deserialize_aws_json_1_1(
                data["eventVariables"]
            )
        )
    if data.get("labels") is not None:
        import capo_frauddetector.types.list_of_strings

        out["labels"] = (
            capo_frauddetector.types.list_of_strings._deserialize_aws_json_1_1(
                data["labels"]
            )
        )
    if data.get("entityTypes") is not None:
        import capo_frauddetector.types.non_empty_list_of_strings

        out["entity_types"] = (
            capo_frauddetector.types.non_empty_list_of_strings._deserialize_aws_json_1_1(
                data["entityTypes"]
            )
        )
    if data.get("eventIngestion") is not None:
        import capo_frauddetector.types.event_ingestion

        out["event_ingestion"] = (
            capo_frauddetector.types.event_ingestion._deserialize_aws_json_1_1(
                data["eventIngestion"]
            )
        )
    if data.get("ingestedEventStatistics") is not None:
        import capo_frauddetector.types.ingested_event_statistics

        out["ingested_event_statistics"] = (
            capo_frauddetector.types.ingested_event_statistics._deserialize_aws_json_1_1(
                data["ingestedEventStatistics"]
            )
        )
    if data.get("lastUpdatedTime") is not None:
        out["last_updated_time"] = data["lastUpdatedTime"]
    if data.get("createdTime") is not None:
        out["created_time"] = data["createdTime"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("eventOrchestration") is not None:
        import capo_frauddetector.types.event_orchestration

        out["event_orchestration"] = (
            capo_frauddetector.types.event_orchestration._deserialize_aws_json_1_1(
                data["eventOrchestration"]
            )
        )
    return out
