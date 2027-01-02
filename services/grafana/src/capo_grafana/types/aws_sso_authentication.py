"""Generated from Smithy shape ``com.amazonaws.grafana#AwsSsoAuthentication``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_grafana.types.sso_client_id


class AwsSsoAuthentication(TypedDict, closed=True):
    sso_client_id: NotRequired["capo_grafana.types.sso_client_id.SSOClientId"]
    """<p>The ID of the IAM Identity Center-managed application that is created by Amazon Managed Grafana.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AwsSsoAuthentication:
    out: AwsSsoAuthentication = {}  # type: ignore[typeddict-item]
    if data.get("ssoClientId") is not None:
        out["sso_client_id"] = data["ssoClientId"]
    return out
