"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#DescribeAppInstanceAdminResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.app_instance_admin


class DescribeAppInstanceAdminResponse(TypedDict, closed=True):
    app_instance_admin: NotRequired[
        "capo_chime_sdk_identity.types.app_instance_admin.AppInstanceAdmin"
    ]
    """<p>The ARN and name of the <code>AppInstanceUser</code>, the ARN of the <code>AppInstance</code>, and the created and last-updated timestamps. All timestamps use epoch milliseconds.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAppInstanceAdminResponse:
    out: DescribeAppInstanceAdminResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppInstanceAdmin") is not None:
        import capo_chime_sdk_identity.types.app_instance_admin

        out["app_instance_admin"] = (
            capo_chime_sdk_identity.types.app_instance_admin._deserialize_json(
                data["AppInstanceAdmin"]
            )
        )
    return out


def _redact_sensitive(value: DescribeAppInstanceAdminResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "app_instance_admin" in value:
        import capo_chime_sdk_identity.types.app_instance_admin

        out["app_instance_admin"] = (
            capo_chime_sdk_identity.types.app_instance_admin._redact_sensitive(
                value["app_instance_admin"]
            )
        )
    return out
