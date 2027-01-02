"""Generated from Smithy shape ``com.amazonaws.workmail#RedactedEwsAvailabilityProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.external_user_name
    import capo_workmail.types.url


class RedactedEwsAvailabilityProvider(TypedDict, closed=True):
    ews_endpoint: NotRequired["capo_workmail.types.url.Url"]
    """<p>The endpoint of the remote EWS server.</p>"""
    ews_username: NotRequired["capo_workmail.types.external_user_name.ExternalUserName"]
    """<p>The username used to authenticate the remote EWS server.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RedactedEwsAvailabilityProvider:
    out: RedactedEwsAvailabilityProvider = {}  # type: ignore[typeddict-item]
    if data.get("EwsEndpoint") is not None:
        out["ews_endpoint"] = data["EwsEndpoint"]
    if data.get("EwsUsername") is not None:
        out["ews_username"] = data["EwsUsername"]
    return out
