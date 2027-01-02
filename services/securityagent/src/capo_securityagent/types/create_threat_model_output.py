"""Generated from Smithy shape ``com.amazonaws.securityagent#CreateThreatModelOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_securityagent.types.assets
    import capo_securityagent.types.cloud_watch_log
    import capo_securityagent.types.document_list
    import capo_securityagent.types.report_destination
    import capo_securityagent.types.service_role


class CreateThreatModelOutput(TypedDict, closed=True):
    threat_model_id: "str"
    """<p>The unique identifier of the created threat model.</p>"""
    title: NotRequired["str"]
    """<p>The title of the threat model.</p>"""
    agent_space_id: NotRequired["str"]
    """<p>The unique identifier of the agent space that contains the threat model.</p>"""
    description: NotRequired["str"]
    """<p>A description of the application or system being threat modeled.</p>"""
    assets: NotRequired["capo_securityagent.types.assets.Assets"]
    """<p>The assets included in the threat model.</p>"""
    scope_docs: NotRequired["capo_securityagent.types.document_list.DocumentList"]
    """<p>The scoped documents for the agent to focus on during threat modeling.</p>"""
    service_role: NotRequired["capo_securityagent.types.service_role.ServiceRole"]
    """<p>The IAM service role used for the threat model.</p>"""
    log_config: NotRequired["capo_securityagent.types.cloud_watch_log.CloudWatchLog"]
    """<p>The CloudWatch Logs configuration for the threat model.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time the threat model was created, in UTC format.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time the threat model was last updated, in UTC format.</p>"""
    report_destination: NotRequired[
        "capo_securityagent.types.report_destination.ReportDestination"
    ]
    """<p>The destination for publishing scan reports to an integrated document provider.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateThreatModelOutput:
    out: CreateThreatModelOutput = {}  # type: ignore[typeddict-item]
    if data.get("threatModelId") is not None:
        out["threat_model_id"] = data["threatModelId"]
    else:
        out["threat_model_id"] = ""
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("agentSpaceId") is not None:
        out["agent_space_id"] = data["agentSpaceId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("assets") is not None:
        import capo_securityagent.types.assets

        out["assets"] = capo_securityagent.types.assets._deserialize_json(
            data["assets"]
        )
    if data.get("scopeDocs") is not None:
        import capo_securityagent.types.document_list

        out["scope_docs"] = capo_securityagent.types.document_list._deserialize_json(
            data["scopeDocs"]
        )
    if data.get("serviceRole") is not None:
        out["service_role"] = data["serviceRole"]
    if data.get("logConfig") is not None:
        import capo_securityagent.types.cloud_watch_log

        out["log_config"] = capo_securityagent.types.cloud_watch_log._deserialize_json(
            data["logConfig"]
        )
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    if data.get("reportDestination") is not None:
        import capo_securityagent.types.report_destination

        out["report_destination"] = (
            capo_securityagent.types.report_destination._deserialize_json(
                data["reportDestination"]
            )
        )
    return out


def _redact_sensitive(value: CreateThreatModelOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "assets" in value:
        import capo_securityagent.types.assets

        out["assets"] = capo_securityagent.types.assets._redact_sensitive(
            value["assets"]
        )
    return out
