"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#CreateAppInstanceAdminResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.chime_arn
    import capo_chime_sdk_identity.types.identity


class CreateAppInstanceAdminResponse(TypedDict, closed=True):
    app_instance_admin: NotRequired["capo_chime_sdk_identity.types.identity.Identity"]
    """<p>The ARN and name of the administrator, the ARN of the <code>AppInstance</code>, and the created and last-updated timestamps. All timestamps use epoch milliseconds.</p>"""
    app_instance_arn: NotRequired["capo_chime_sdk_identity.types.chime_arn.ChimeArn"]
    """<p>The ARN of the of the admin for the <code>AppInstance</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAppInstanceAdminResponse:
    out: CreateAppInstanceAdminResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppInstanceAdmin") is not None:
        import capo_chime_sdk_identity.types.identity

        out["app_instance_admin"] = (
            capo_chime_sdk_identity.types.identity._deserialize_json(
                data["AppInstanceAdmin"]
            )
        )
    if data.get("AppInstanceArn") is not None:
        out["app_instance_arn"] = data["AppInstanceArn"]
    return out


def _redact_sensitive(value: CreateAppInstanceAdminResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "app_instance_admin" in value:
        import capo_chime_sdk_identity.types.identity

        out["app_instance_admin"] = (
            capo_chime_sdk_identity.types.identity._redact_sensitive(
                value["app_instance_admin"]
            )
        )
    return out
