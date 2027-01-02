"""Generated from Smithy shape ``com.amazonaws.licensemanager#GetAccessTokenResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.token_string


class GetAccessTokenResponse(TypedDict, closed=True):
    access_token: NotRequired["capo_license_manager.types.token_string.TokenString"]
    """<p>Temporary access token.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAccessTokenResponse:
    out: GetAccessTokenResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccessToken") is not None:
        out["access_token"] = data["AccessToken"]
    return out
