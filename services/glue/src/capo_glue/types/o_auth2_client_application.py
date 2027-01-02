"""Generated from Smithy shape ``com.amazonaws.glue#OAuth2ClientApplication``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.aws_managed_client_application_reference
    import capo_glue.types.user_managed_client_application_client_id


class OAuth2ClientApplication(TypedDict, closed=True):
    user_managed_client_application_client_id: NotRequired[
        "capo_glue.types.user_managed_client_application_client_id.UserManagedClientApplicationClientId"
    ]
    """<p>The client application clientID if the ClientAppType is <code>USER_MANAGED</code>.</p>"""
    aws_managed_client_application_reference: NotRequired[
        "capo_glue.types.aws_managed_client_application_reference.AWSManagedClientApplicationReference"
    ]
    """<p>The reference to the SaaS-side client app that is Amazon Web Services managed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OAuth2ClientApplication) -> dict:
    out: dict = {}
    if "user_managed_client_application_client_id" in value:
        out["UserManagedClientApplicationClientId"] = value[
            "user_managed_client_application_client_id"
        ]
    if "aws_managed_client_application_reference" in value:
        out["AWSManagedClientApplicationReference"] = value[
            "aws_managed_client_application_reference"
        ]
    return out


def _deserialize_aws_json_1_1(data: dict) -> OAuth2ClientApplication:
    out: OAuth2ClientApplication = {}  # type: ignore[typeddict-item]
    if data.get("UserManagedClientApplicationClientId") is not None:
        out["user_managed_client_application_client_id"] = data[
            "UserManagedClientApplicationClientId"
        ]
    if data.get("AWSManagedClientApplicationReference") is not None:
        out["aws_managed_client_application_reference"] = data[
            "AWSManagedClientApplicationReference"
        ]
    return out
