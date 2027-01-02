"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#UpdateAppInstanceUserRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.chime_arn
    import capo_chime_sdk_identity.types.metadata
    import capo_chime_sdk_identity.types.user_name


class UpdateAppInstanceUserRequest(TypedDict, closed=True):
    app_instance_user_arn: "capo_chime_sdk_identity.types.chime_arn.ChimeArn"
    """<p>The ARN of the <code>AppInstanceUser</code>.</p>"""
    name: "capo_chime_sdk_identity.types.user_name.UserName"
    """<p>The name of the <code>AppInstanceUser</code>.</p>"""
    metadata: "capo_chime_sdk_identity.types.metadata.Metadata"
    """<p>The metadata of the <code>AppInstanceUser</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAppInstanceUserRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    out["Metadata"] = value["metadata"]
    return out


def _redact_sensitive(value: UpdateAppInstanceUserRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "metadata" in value:
        out["metadata"] = "*** Sensitive Data Redacted ***"
    return out
