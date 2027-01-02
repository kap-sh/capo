"""Generated from Smithy shape ``com.amazonaws.finspacedata#AwsCredentials``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.access_key_id
    import capo_finspace_data.types.secret_access_key
    import capo_finspace_data.types.session_token
    import capo_finspace_data.types.timestamp_epoch


class AwsCredentials(TypedDict, closed=True):
    access_key_id: NotRequired["capo_finspace_data.types.access_key_id.AccessKeyId"]
    """<p> The unique identifier for the security credentials.</p>"""
    secret_access_key: NotRequired[
        "capo_finspace_data.types.secret_access_key.SecretAccessKey"
    ]
    """<p> The secret access key that can be used to sign requests.</p>"""
    session_token: NotRequired["capo_finspace_data.types.session_token.SessionToken"]
    """<p> The token that users must pass to use the credentials.</p>"""
    expiration: "capo_finspace_data.types.timestamp_epoch.TimestampEpoch"
    """<p> The Epoch time when the current credentials expire.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AwsCredentials:
    out: AwsCredentials = {}  # type: ignore[typeddict-item]
    if data.get("accessKeyId") is not None:
        out["access_key_id"] = data["accessKeyId"]
    if data.get("secretAccessKey") is not None:
        out["secret_access_key"] = data["secretAccessKey"]
    if data.get("sessionToken") is not None:
        out["session_token"] = data["sessionToken"]
    if data.get("expiration") is not None:
        out["expiration"] = data["expiration"]
    else:
        out["expiration"] = 0
    return out
