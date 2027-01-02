"""Generated from Smithy shape ``com.amazonaws.ssoadmin#GetApplicationSessionConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.user_background_session_application_status


class GetApplicationSessionConfigurationResponse(TypedDict, closed=True):
    user_background_session_application_status: NotRequired[
        "capo_sso_admin.types.user_background_session_application_status.UserBackgroundSessionApplicationStatus"
    ]
    """<p>The status of user background sessions for the application. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetApplicationSessionConfigurationResponse:
    out: GetApplicationSessionConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserBackgroundSessionApplicationStatus") is not None:
        import capo_sso_admin.types.user_background_session_application_status

        out["user_background_session_application_status"] = (
            capo_sso_admin.types.user_background_session_application_status._deserialize_aws_json_1_1(
                data["UserBackgroundSessionApplicationStatus"]
            )
        )
    return out
