"""Generated from Smithy shape ``com.amazonaws.securityhub#JiraCloudDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.connector_auth_status
    import capo_securityhub.types.non_empty_string


class JiraCloudDetail(TypedDict, closed=True):
    cloud_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The cloud id of the Jira Cloud.</p>"""
    project_key: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The projectKey of Jira Cloud.</p>"""
    domain: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The URL domain of your Jira Cloud instance.</p>"""
    auth_url: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The URL to provide to customers for OAuth auth code flow.</p>"""
    auth_status: NotRequired[
        "capo_securityhub.types.connector_auth_status.ConnectorAuthStatus"
    ]
    """<p>The status of the authorization between Jira Cloud and the service.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JiraCloudDetail:
    out: JiraCloudDetail = {}  # type: ignore[typeddict-item]
    if data.get("CloudId") is not None:
        out["cloud_id"] = data["CloudId"]
    if data.get("ProjectKey") is not None:
        out["project_key"] = data["ProjectKey"]
    if data.get("Domain") is not None:
        out["domain"] = data["Domain"]
    if data.get("AuthUrl") is not None:
        out["auth_url"] = data["AuthUrl"]
    if data.get("AuthStatus") is not None:
        import capo_securityhub.types.connector_auth_status

        out["auth_status"] = (
            capo_securityhub.types.connector_auth_status._deserialize_json(
                data["AuthStatus"]
            )
        )
    return out
