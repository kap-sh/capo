"""Generated from Smithy shape ``com.amazonaws.securityhub#CspmHealthCheck``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.cspm_connector_status
    import capo_securityhub.types.health_issue_list
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.timestamp


class CspmHealthCheck(TypedDict, closed=True):
    connector_status: NotRequired[
        "capo_securityhub.types.cspm_connector_status.CspmConnectorStatus"
    ]
    """<p>The connectivity status of the connector.</p>"""
    message: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A message describing the reason for the current connector status.</p>"""
    last_checked_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The ISO 8601 UTC timestamp indicating when the health status was last checked.</p>"""
    issues: NotRequired["capo_securityhub.types.health_issue_list.HealthIssueList"]
    """<p>A list of health issues associated with the connector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CspmHealthCheck:
    out: CspmHealthCheck = {}  # type: ignore[typeddict-item]
    if data.get("ConnectorStatus") is not None:
        import capo_securityhub.types.cspm_connector_status

        out["connector_status"] = (
            capo_securityhub.types.cspm_connector_status._deserialize_json(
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
