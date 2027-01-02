"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#Observation``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.account_id
    import capo_cloudwatchomni.types.observation_anomaly_list
    import capo_cloudwatchomni.types.observation_id
    import capo_cloudwatchomni.types.observation_node_list
    import capo_cloudwatchomni.types.observation_reasoning
    import capo_cloudwatchomni.types.observation_severity
    import capo_cloudwatchomni.types.observation_status
    import capo_cloudwatchomni.types.observation_summary_text
    import capo_cloudwatchomni.types.observation_title
    import capo_cloudwatchomni.types.related_change_list


class Observation(TypedDict, closed=True):
    observation_id: "capo_cloudwatchomni.types.observation_id.ObservationId"
    """The unique identifier of the observation."""
    account_id: "capo_cloudwatchomni.types.account_id.AccountId"
    """The account the observation belongs to."""
    title: "capo_cloudwatchomni.types.observation_title.ObservationTitle"
    """A short human-readable headline for the observation."""
    summary: "capo_cloudwatchomni.types.observation_summary_text.ObservationSummaryText"
    """A human-readable summary of what was found."""
    severity: "capo_cloudwatchomni.types.observation_severity.ObservationSeverity"
    """The severity assigned to the observation."""
    status: "capo_cloudwatchomni.types.observation_status.ObservationStatus"
    """The current status of the observation."""
    reasoning: "capo_cloudwatchomni.types.observation_reasoning.ObservationReasoning"
    """The explanation of how the correlated anomalies led to this observation. It is either plain text, or a JSON array written as a string, where each element is an object with a statement and the anomalyIds that statement is based on, in the order of the explanation. It is the array form only if it parses as a JSON array of objects, each with a statement; any other value is plain text. The value can be empty."""
    anomalies: (
        "capo_cloudwatchomni.types.observation_anomaly_list.ObservationAnomalyList"
    )
    """The identifiers of the anomalies this observation correlates. At most 100 are listed: when it correlates more, the 100 most recent."""
    affected_nodes: NotRequired[
        "capo_cloudwatchomni.types.observation_node_list.ObservationNodeList"
    ]
    """The nodes this observation affects."""
    related_changes: NotRequired[
        "capo_cloudwatchomni.types.related_change_list.RelatedChangeList"
    ]
    """The changes that the observation cites as related, oldest first. A change tied to more than one node appears once for each node, with the same changeId. At most 50 are listed: when the observation cites more, the 50 oldest. Absent when it cites none."""
    created_at: "datetime.datetime"
    """When the observation was created."""
    updated_at: "datetime.datetime"
    """When the observation was last modified."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Observation:
    out: Observation = {}  # type: ignore[typeddict-item]
    if data.get("observationId") is not None:
        out["observation_id"] = data["observationId"]
    else:
        out["observation_id"] = ""
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("summary") is not None:
        out["summary"] = data["summary"]
    else:
        out["summary"] = ""
    if data.get("severity") is not None:
        import capo_cloudwatchomni.types.observation_severity

        out["severity"] = (
            capo_cloudwatchomni.types.observation_severity._deserialize_cbor(
                data["severity"]
            )
        )
    else:
        import typing

        out["severity"] = typing.cast(
            "capo_cloudwatchomni.types.observation_severity.ObservationSeverity", ""
        )
    if data.get("status") is not None:
        import capo_cloudwatchomni.types.observation_status

        out["status"] = capo_cloudwatchomni.types.observation_status._deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_cloudwatchomni.types.observation_status.ObservationStatus", ""
        )
    if data.get("reasoning") is not None:
        out["reasoning"] = data["reasoning"]
    else:
        out["reasoning"] = ""
    if data.get("anomalies") is not None:
        import capo_cloudwatchomni.types.observation_anomaly_list

        out["anomalies"] = (
            capo_cloudwatchomni.types.observation_anomaly_list._deserialize_cbor(
                data["anomalies"]
            )
        )
    else:
        out["anomalies"] = []
    if data.get("affectedNodes") is not None:
        import capo_cloudwatchomni.types.observation_node_list

        out["affected_nodes"] = (
            capo_cloudwatchomni.types.observation_node_list._deserialize_cbor(
                data["affectedNodes"]
            )
        )
    if data.get("relatedChanges") is not None:
        import capo_cloudwatchomni.types.related_change_list

        out["related_changes"] = (
            capo_cloudwatchomni.types.related_change_list._deserialize_cbor(
                data["relatedChanges"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["created_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp._deserialize_cbor(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["updated_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp._deserialize_cbor(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out


def _redact_sensitive(value: Observation) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "title" in value:
        out["title"] = "*** Sensitive Data Redacted ***"
    if "summary" in value:
        out["summary"] = "*** Sensitive Data Redacted ***"
    if "reasoning" in value:
        out["reasoning"] = "*** Sensitive Data Redacted ***"
    if "anomalies" in value:
        out["anomalies"] = "*** Sensitive Data Redacted ***"
    if "affected_nodes" in value:
        out["affected_nodes"] = "*** Sensitive Data Redacted ***"
    if "related_changes" in value:
        out["related_changes"] = "*** Sensitive Data Redacted ***"
    return out
