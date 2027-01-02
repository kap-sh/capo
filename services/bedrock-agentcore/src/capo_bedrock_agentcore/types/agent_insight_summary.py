"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AgentInsightSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_bedrock_agentcore.types.agent_application_name
    import capo_bedrock_agentcore.types.agent_insight_archive_status
    import capo_bedrock_agentcore.types.agent_insight_customer_metadata_status
    import capo_bedrock_agentcore.types.agent_insight_id
    import capo_bedrock_agentcore.types.batch_evaluation_id
    import capo_bedrock_agentcore.types.insight_description
    import capo_bedrock_agentcore.types.insight_name
    import capo_bedrock_agentcore.types.insight_type


class AgentInsightSummary(TypedDict, closed=True):
    type: "capo_bedrock_agentcore.types.insight_type.InsightType"
    name: "capo_bedrock_agentcore.types.insight_name.InsightName"
    """<p>A generated display label for the Agent Insight. This is a human-readable summary of the detected pattern, not an identifier.</p>"""
    description: "capo_bedrock_agentcore.types.insight_description.InsightDescription"
    """<p>A generated description of the Agent Insight that explains the detected pattern and its observed behavior across sessions.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time when the Agent Insight was first created.</p>"""
    affected_session_count: NotRequired["int"]
    """<p>The number of sessions affected by the insight pattern.</p>"""
    agent_insight_id: "capo_bedrock_agentcore.types.agent_insight_id.AgentInsightId"
    """<p>The unique identifier of the Agent Insight.</p>"""
    application_name: (
        "capo_bedrock_agentcore.types.agent_application_name.AgentApplicationName"
    )
    """<p>The application that the Agent Insight belongs to.</p>"""
    batch_evaluation_id: NotRequired[
        "capo_bedrock_agentcore.types.batch_evaluation_id.BatchEvaluationId"
    ]
    """The Batch Evaluation that produced this Insight, when applicable."""
    customer_metadata_status: "capo_bedrock_agentcore.types.agent_insight_customer_metadata_status.AgentInsightCustomerMetadataStatus"
    """<p>Specifies whether customer-encrypted metadata is available for the Agent Insight.</p>"""
    updated_at: "datetime.datetime"
    """<p>The date and time when the Agent Insight was last updated.</p>"""
    archive_status: "capo_bedrock_agentcore.types.agent_insight_archive_status.AgentInsightArchiveStatus"
    """<p>Specifies whether the Agent Insight is active or archived. Valid values:</p> <ul> <li> <p> <code>ACTIVE</code> - The insight is currently active.</p> </li> <li> <p> <code>ARCHIVED</code> - The insight has been archived.</p> </li> </ul>"""
    last_seen_at: NotRequired["datetime.datetime"]
    """<p>The most recent date and time when the insight pattern was observed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgentInsightSummary:
    out: AgentInsightSummary = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_bedrock_agentcore.types.insight_type

        out["type"] = capo_bedrock_agentcore.types.insight_type._deserialize_json(
            data["type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_bedrock_agentcore.types.insight_type.InsightType", ""
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("affectedSessionCount") is not None:
        out["affected_session_count"] = data["affectedSessionCount"]
    if data.get("agentInsightId") is not None:
        out["agent_insight_id"] = data["agentInsightId"]
    else:
        out["agent_insight_id"] = ""
    if data.get("applicationName") is not None:
        out["application_name"] = data["applicationName"]
    else:
        out["application_name"] = ""
    if data.get("batchEvaluationId") is not None:
        out["batch_evaluation_id"] = data["batchEvaluationId"]
    if data.get("customerMetadataStatus") is not None:
        import capo_bedrock_agentcore.types.agent_insight_customer_metadata_status

        out["customer_metadata_status"] = (
            capo_bedrock_agentcore.types.agent_insight_customer_metadata_status._deserialize_json(
                data["customerMetadataStatus"]
            )
        )
    else:
        import typing

        out["customer_metadata_status"] = typing.cast(
            "capo_bedrock_agentcore.types.agent_insight_customer_metadata_status.AgentInsightCustomerMetadataStatus",
            "",
        )
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("archiveStatus") is not None:
        import capo_bedrock_agentcore.types.agent_insight_archive_status

        out["archive_status"] = (
            capo_bedrock_agentcore.types.agent_insight_archive_status._deserialize_json(
                data["archiveStatus"]
            )
        )
    else:
        import typing

        out["archive_status"] = typing.cast(
            "capo_bedrock_agentcore.types.agent_insight_archive_status.AgentInsightArchiveStatus",
            "",
        )
    if data.get("lastSeenAt") is not None:
        import datetime

        out["last_seen_at"] = datetime.datetime.fromisoformat(
            data["lastSeenAt"].replace("Z", "+00:00")
        )
    return out


def _redact_sensitive(value: AgentInsightSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
