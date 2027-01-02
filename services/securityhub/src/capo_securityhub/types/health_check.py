"""Generated from Smithy shape ``com.amazonaws.securityhub#HealthCheck``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.connector_status
    import capo_securityhub.types.health_issue_list
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.timestamp


class HealthCheck(TypedDict, closed=True):
    connector_status: NotRequired[
        "capo_securityhub.types.connector_status.ConnectorStatus"
    ]
    """<p>The status of the connectorV2.</p>"""
    message: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The message for the reason of connectorStatus change.</p>"""
    last_checked_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>ISO 8601 UTC timestamp for the time check the health status of the connectorV2.</p>"""
    issues: NotRequired["capo_securityhub.types.health_issue_list.HealthIssueList"]
    """<p>A list of health issues associated with the connector, including error codes and messages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HealthCheck:
    out: HealthCheck = {}  # type: ignore[typeddict-item]
    if data.get("ConnectorStatus") is not None:
        import capo_securityhub.types.connector_status

        out["connector_status"] = (
            capo_securityhub.types.connector_status._deserialize_json(
                data["ConnectorStatus"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("LastCheckedAt") is not None:
        import capo_securityhub.types.timestamp

        out["last_checked_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["LastCheckedAt"]
        )
    if data.get("Issues") is not None:
        import capo_securityhub.types.health_issue_list

        out["issues"] = capo_securityhub.types.health_issue_list._deserialize_json(
            data["Issues"]
        )
    return out
