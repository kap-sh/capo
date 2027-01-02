"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreatePresignedDomainUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.domain_id
    import capo_sagemaker.types.expires_in_seconds
    import capo_sagemaker.types.landing_uri
    import capo_sagemaker.types.session_expiration_duration_in_seconds
    import capo_sagemaker.types.space_name
    import capo_sagemaker.types.user_profile_name


class CreatePresignedDomainUrlRequest(TypedDict, closed=True):
    domain_id: NotRequired["capo_sagemaker.types.domain_id.DomainId"]
    """<p>The domain ID.</p>"""
    user_profile_name: NotRequired[
        "capo_sagemaker.types.user_profile_name.UserProfileName"
    ]
    """<p>The name of the UserProfile to sign-in as.</p>"""
    session_expiration_duration_in_seconds: NotRequired[
        "capo_sagemaker.types.session_expiration_duration_in_seconds.SessionExpirationDurationInSeconds"
    ]
    """<p>The session expiration duration in seconds. This value defaults to 43200.</p>"""
    expires_in_seconds: NotRequired[
        "capo_sagemaker.types.expires_in_seconds.ExpiresInSeconds"
    ]
    """<p>The number of seconds until the pre-signed URL expires. This value defaults to 300.</p>"""
    space_name: NotRequired["capo_sagemaker.types.space_name.SpaceName"]
    """<p>The name of the space.</p>"""
    landing_uri: NotRequired["capo_sagemaker.types.landing_uri.LandingUri"]
    """<p>The landing page that the user is directed to when accessing the presigned URL. Using this value, users can access Studio or Studio Classic, even if it is not the default experience for the domain. The supported values are:</p> <ul> <li> <p> <code>studio::relative/path</code>: Directs users to the relative path in Studio.</p> </li> <li> <p> <code>app:JupyterServer:relative/path</code>: Directs users to the relative path in the Studio Classic application.</p> </li> <li> <p> <code>app:JupyterLab:relative/path</code>: Directs users to the relative path in the JupyterLab application.</p> </li> <li> <p> <code>app:RStudioServerPro:relative/path</code>: Directs users to the relative path in the RStudio application.</p> </li> <li> <p> <code>app:CodeEditor:relative/path</code>: Directs users to the relative path in the Code Editor, based on Code-OSS, Visual Studio Code - Open Source application.</p> </li> <li> <p> <code>app:Canvas:relative/path</code>: Directs users to the relative path in the Canvas application.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreatePresignedDomainUrlRequest) -> dict:
    out: dict = {}
    if "domain_id" in value:
        out["DomainId"] = value["domain_id"]
    if "user_profile_name" in value:
        out["UserProfileName"] = value["user_profile_name"]
    if "session_expiration_duration_in_seconds" in value:
        out["SessionExpirationDurationInSeconds"] = value[
            "session_expiration_duration_in_seconds"
        ]
    if "expires_in_seconds" in value:
        out["ExpiresInSeconds"] = value["expires_in_seconds"]
    if "space_name" in value:
        out["SpaceName"] = value["space_name"]
    if "landing_uri" in value:
        out["LandingUri"] = value["landing_uri"]
    return out
