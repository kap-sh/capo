"""Generated from Smithy shape ``com.amazonaws.qbusiness#Application``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.application_name
    import capo_qbusiness.types.application_status
    import capo_qbusiness.types.identity_type
    import capo_qbusiness.types.quick_sight_configuration
    import capo_qbusiness.types.timestamp


class Application(TypedDict, closed=True):
    display_name: NotRequired["capo_qbusiness.types.application_name.ApplicationName"]
    """<p>The name of the Amazon Q Business application.</p>"""
    application_id: NotRequired["capo_qbusiness.types.application_id.ApplicationId"]
    """<p>The identifier for the Amazon Q Business application.</p>"""
    created_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the Amazon Q Business application was created.</p>"""
    updated_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the Amazon Q Business application was last updated. </p>"""
    status: NotRequired["capo_qbusiness.types.application_status.ApplicationStatus"]
    """<p>The status of the Amazon Q Business application. The application is ready to use when the status is <code>ACTIVE</code>.</p>"""
    identity_type: NotRequired["capo_qbusiness.types.identity_type.IdentityType"]
    """<p>The authentication type being used by a Amazon Q Business application.</p>"""
    quick_sight_configuration: NotRequired[
        "capo_qbusiness.types.quick_sight_configuration.QuickSightConfiguration"
    ]
    """<p>The Amazon Quick Suite configuration for an Amazon Q Business application that uses Quick Suite as the identity provider.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Application:
    out: Application = {}  # type: ignore[typeddict-item]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    if data.get("createdAt") is not None:
        import capo_qbusiness.types.timestamp

        out["created_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_qbusiness.types.timestamp

        out["updated_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("status") is not None:
        import capo_qbusiness.types.application_status

        out["status"] = capo_qbusiness.types.application_status._deserialize_json(
            data["status"]
        )
    if data.get("identityType") is not None:
        import capo_qbusiness.types.identity_type

        out["identity_type"] = capo_qbusiness.types.identity_type._deserialize_json(
            data["identityType"]
        )
    if data.get("quickSightConfiguration") is not None:
        import capo_qbusiness.types.quick_sight_configuration

        out["quick_sight_configuration"] = (
            capo_qbusiness.types.quick_sight_configuration._deserialize_json(
                data["quickSightConfiguration"]
            )
        )
    return out
