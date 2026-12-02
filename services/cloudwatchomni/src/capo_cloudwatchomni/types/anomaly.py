"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#Anomaly``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.anomaly_description
    import capo_cloudwatchomni.types.anomaly_details
    import capo_cloudwatchomni.types.anomaly_id
    import capo_cloudwatchomni.types.anomaly_signal_type
    import capo_cloudwatchomni.types.evidence_list
    import capo_cloudwatchomni.types.node_type
    import capo_cloudwatchomni.types.service_name
    import capo_cloudwatchomni.types.severity


class Anomaly(TypedDict, closed=True):
    anomaly_id: "capo_cloudwatchomni.types.anomaly_id.AnomalyId"
    """The unique identifier of the anomaly episode."""
    service: "capo_cloudwatchomni.types.service_name.ServiceName"
    """The monitored service the anomaly was detected on."""
    signal_type: "capo_cloudwatchomni.types.anomaly_signal_type.AnomalySignalType"
    """The kind of telemetry signal the anomaly was detected in."""
    anomaly_type: NotRequired["str"]
    """The analyzer-specific classification of what kind of anomaly this is."""
    severity: NotRequired["capo_cloudwatchomni.types.severity.Severity"]
    """The severity of the anomaly as most recently evaluated."""
    description: NotRequired[
        "capo_cloudwatchomni.types.anomaly_description.AnomalyDescription"
    ]
    """A human-readable description of the detected behavior. Sensitive customer content."""
    last_seen_at: NotRequired["datetime.datetime"]
    """Timestamp of the most recent occurrence in this episode, serialized as epoch seconds."""
    first_seen_at: NotRequired["datetime.datetime"]
    """Timestamp of the first occurrence in this episode, serialized as epoch seconds."""
    details: NotRequired["capo_cloudwatchomni.types.anomaly_details.AnomalyDetails"]
    """Arbitrary key-value details. Nested values are flattened to strings. Sensitive customer content."""
    title: NotRequired[
        "capo_cloudwatchomni.types.anomaly_description.AnomalyDescription"
    ]
    """Short human-readable label assigned by the analyzer. Sensitive customer content."""
    occurrence_count: NotRequired["int"]
    """Total occurrences merged into this anomaly episode."""
    source_account_id: NotRequired["str"]
    """Account that produced the signal (may differ from owner for centralized monitoring)."""
    source_region: NotRequired["str"]
    """Region where the source signal was produced."""
    node_id: NotRequired["str"]
    """Topology graph node ID resolved at write time. Absent when the topology resolver could not match the service to a graph node."""
    node_type: NotRequired["capo_cloudwatchomni.types.node_type.NodeType"]
    """Whether the node is a service, a resource, or a remote service."""
    cloud_provider: NotRequired["str"]
    """Cloud provider from the topology node identity (e.g. "aws", "azure")."""
    evidence_samples: NotRequired[
        "capo_cloudwatchomni.types.evidence_list.EvidenceList"
    ]
    """Up to 100 timestamped per-occurrence samples."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Anomaly) -> dict:
    out: dict = {}
    out["anomalyId"] = value["anomaly_id"]
    out["service"] = value["service"]
    import capo_cloudwatchomni.types.anomaly_signal_type

    out["signalType"] = capo_cloudwatchomni.types.anomaly_signal_type.serialize_cbor(
        value["signal_type"]
    )
    if "anomaly_type" in value:
        out["anomalyType"] = value["anomaly_type"]
    if "severity" in value:
        import capo_cloudwatchomni.types.severity

        out["severity"] = capo_cloudwatchomni.types.severity.serialize_cbor(
            value["severity"]
        )
    if "description" in value:
        out["description"] = value["description"]
    if "last_seen_at" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["lastSeenAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
            value["last_seen_at"]
        )
    if "first_seen_at" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["firstSeenAt"] = (
            capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
                value["first_seen_at"]
            )
        )
    if "details" in value:
        import capo_cloudwatchomni.types.anomaly_details

        out["details"] = capo_cloudwatchomni.types.anomaly_details.serialize_cbor(
            value["details"]
        )
    if "title" in value:
        out["title"] = value["title"]
    if "occurrence_count" in value:
        out["occurrenceCount"] = value["occurrence_count"]
    if "source_account_id" in value:
        out["sourceAccountId"] = value["source_account_id"]
    if "source_region" in value:
        out["sourceRegion"] = value["source_region"]
    if "node_id" in value:
        out["nodeId"] = value["node_id"]
    if "node_type" in value:
        import capo_cloudwatchomni.types.node_type

        out["nodeType"] = capo_cloudwatchomni.types.node_type.serialize_cbor(
            value["node_type"]
        )
    if "cloud_provider" in value:
        out["cloudProvider"] = value["cloud_provider"]
    if "evidence_samples" in value:
        import capo_cloudwatchomni.types.evidence_list

        out["evidenceSamples"] = capo_cloudwatchomni.types.evidence_list.serialize_cbor(
            value["evidence_samples"]
        )
    return out


def deserialize_cbor(data: dict) -> Anomaly:
    out: Anomaly = {}  # type: ignore[typeddict-item]
    if data.get("anomalyId") is not None:
        out["anomaly_id"] = data["anomalyId"]
    else:
        out["anomaly_id"] = ""
    if data.get("service") is not None:
        out["service"] = data["service"]
    else:
        out["service"] = ""
    if data.get("signalType") is not None:
        import capo_cloudwatchomni.types.anomaly_signal_type

        out["signal_type"] = (
            capo_cloudwatchomni.types.anomaly_signal_type.deserialize_cbor(
                data["signalType"]
            )
        )
    else:
        import typing

        out["signal_type"] = typing.cast(
            "capo_cloudwatchomni.types.anomaly_signal_type.AnomalySignalType", ""
        )
    if data.get("anomalyType") is not None:
        out["anomaly_type"] = data["anomalyType"]
    if data.get("severity") is not None:
        import capo_cloudwatchomni.types.severity

        out["severity"] = capo_cloudwatchomni.types.severity.deserialize_cbor(
            data["severity"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("lastSeenAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["last_seen_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["lastSeenAt"]
            )
        )
    if data.get("firstSeenAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["first_seen_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["firstSeenAt"]
            )
        )
    if data.get("details") is not None:
        import capo_cloudwatchomni.types.anomaly_details

        out["details"] = capo_cloudwatchomni.types.anomaly_details.deserialize_cbor(
            data["details"]
        )
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("occurrenceCount") is not None:
        out["occurrence_count"] = data["occurrenceCount"]
    if data.get("sourceAccountId") is not None:
        out["source_account_id"] = data["sourceAccountId"]
    if data.get("sourceRegion") is not None:
        out["source_region"] = data["sourceRegion"]
    if data.get("nodeId") is not None:
        out["node_id"] = data["nodeId"]
    if data.get("nodeType") is not None:
        import capo_cloudwatchomni.types.node_type

        out["node_type"] = capo_cloudwatchomni.types.node_type.deserialize_cbor(
            data["nodeType"]
        )
    if data.get("cloudProvider") is not None:
        out["cloud_provider"] = data["cloudProvider"]
    if data.get("evidenceSamples") is not None:
        import capo_cloudwatchomni.types.evidence_list

        out["evidence_samples"] = (
            capo_cloudwatchomni.types.evidence_list.deserialize_cbor(
                data["evidenceSamples"]
            )
        )
    return out


def redact_sensitive(value: Anomaly) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "details" in value:
        out["details"] = "*** Sensitive Data Redacted ***"
    if "title" in value:
        out["title"] = "*** Sensitive Data Redacted ***"
    if "evidence_samples" in value:
        import capo_cloudwatchomni.types.evidence_list

        out["evidence_samples"] = (
            capo_cloudwatchomni.types.evidence_list.redact_sensitive(
                value["evidence_samples"]
            )
        )
    return out
