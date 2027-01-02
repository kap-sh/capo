"""Generated from Smithy shape ``com.amazonaws.amp#AnomalyDetectorDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_amp.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_amp.types.anomaly_detector_alias
    import capo_amp.types.anomaly_detector_arn
    import capo_amp.types.anomaly_detector_configuration
    import capo_amp.types.anomaly_detector_evaluation_interval
    import capo_amp.types.anomaly_detector_id
    import capo_amp.types.anomaly_detector_missing_data_action
    import capo_amp.types.anomaly_detector_status
    import capo_amp.types.prometheus_metric_label_map
    import capo_amp.types.tag_map


class AnomalyDetectorDescription(TypedDict, closed=True):
    arn: "capo_amp.types.anomaly_detector_arn.AnomalyDetectorArn"
    """<p>The Amazon Resource Name (ARN) of the anomaly detector.</p>"""
    anomaly_detector_id: "capo_amp.types.anomaly_detector_id.AnomalyDetectorId"
    """<p>The unique identifier of the anomaly detector.</p>"""
    alias: "capo_amp.types.anomaly_detector_alias.AnomalyDetectorAlias"
    """<p>The user-friendly name of the anomaly detector.</p>"""
    evaluation_interval_in_seconds: NotRequired[
        "capo_amp.types.anomaly_detector_evaluation_interval.AnomalyDetectorEvaluationInterval"
    ]
    """<p>The frequency, in seconds, at which the anomaly detector evaluates metrics.</p>"""
    missing_data_action: NotRequired[
        "capo_amp.types.anomaly_detector_missing_data_action.AnomalyDetectorMissingDataAction"
    ]
    """<p>The action taken when data is missing during evaluation.</p>"""
    configuration: NotRequired[
        "capo_amp.types.anomaly_detector_configuration.AnomalyDetectorConfiguration"
    ]
    """<p>The algorithm configuration of the anomaly detector.</p>"""
    labels: NotRequired[
        "capo_amp.types.prometheus_metric_label_map.PrometheusMetricLabelMap"
    ]
    """<p>The Amazon Managed Service for Prometheus metric labels associated with the anomaly detector.</p>"""
    status: "capo_amp.types.anomaly_detector_status.AnomalyDetectorStatus"
    """<p>The current status of the anomaly detector.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the anomaly detector was created.</p>"""
    modified_at: "datetime.datetime"
    """<p>The timestamp when the anomaly detector was last modified.</p>"""
    tags: NotRequired["capo_amp.types.tag_map.TagMap"]
    """<p>The tags applied to the anomaly detector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnomalyDetectorDescription:
    out: AnomalyDetectorDescription = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("anomalyDetectorId") is not None:
        out["anomaly_detector_id"] = data["anomalyDetectorId"]
    else:
        out["anomaly_detector_id"] = ""
    if data.get("alias") is not None:
        out["alias"] = data["alias"]
    else:
        out["alias"] = ""
    if data.get("evaluationIntervalInSeconds") is not None:
        out["evaluation_interval_in_seconds"] = data["evaluationIntervalInSeconds"]
    if data.get("missingDataAction") is not None:
        import capo_amp.types.anomaly_detector_missing_data_action

        out["missing_data_action"] = (
            capo_amp.types.anomaly_detector_missing_data_action._deserialize_json(
                data["missingDataAction"]
            )
        )
    if data.get("configuration") is not None:
        import capo_amp.types.anomaly_detector_configuration

        out["configuration"] = (
            capo_amp.types.anomaly_detector_configuration._deserialize_json(
                data["configuration"]
            )
        )
    if data.get("labels") is not None:
        import capo_amp.types.prometheus_metric_label_map

        out["labels"] = capo_amp.types.prometheus_metric_label_map._deserialize_json(
            data["labels"]
        )
    if data.get("status") is not None:
        import capo_amp.types.anomaly_detector_status

        out["status"] = capo_amp.types.anomaly_detector_status._deserialize_json(
            data["status"]
        )
    else:
        raise DeserializationError("AnomalyDetectorDescription.status required")
    if data.get("createdAt") is not None:
        import capo_amp.types._prelude.timestamp

        out["created_at"] = capo_amp.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("modifiedAt") is not None:
        import capo_amp.types._prelude.timestamp

        out["modified_at"] = capo_amp.types._prelude.timestamp._deserialize_json(
            data["modifiedAt"]
        )
    else:
        import datetime

        out["modified_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("tags") is not None:
        import capo_amp.types.tag_map

        out["tags"] = capo_amp.types.tag_map._deserialize_json(data["tags"])
    return out
