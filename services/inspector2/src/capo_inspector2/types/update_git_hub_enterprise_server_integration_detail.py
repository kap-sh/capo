"""Generated from Smithy shape ``com.amazonaws.inspector2#UpdateGitHubEnterpriseServerIntegrationDetail``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_inspector2.errors import DeserializationError, SerializationError
from capo_inspector2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_inspector2.types.git_hub_enterprise_server_app_registration_detail
    import capo_inspector2.types.update_git_hub_enterprise_server_app_installation_detail


class UpdateGitHubEnterpriseServerIntegrationDetailAppInstallationMember(
    TypedDict, closed=True
):
    appInstallation: "capo_inspector2.types.update_git_hub_enterprise_server_app_installation_detail.UpdateGitHubEnterpriseServerAppInstallationDetail"


class UpdateGitHubEnterpriseServerIntegrationDetailAppRegistrationMember(
    TypedDict, closed=True
):
    appRegistration: "capo_inspector2.types.git_hub_enterprise_server_app_registration_detail.GitHubEnterpriseServerAppRegistrationDetail"


UpdateGitHubEnterpriseServerIntegrationDetail: TypeAlias = (
    UpdateGitHubEnterpriseServerIntegrationDetailAppInstallationMember
    | UpdateGitHubEnterpriseServerIntegrationDetailAppRegistrationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: UpdateGitHubEnterpriseServerIntegrationDetail) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UpdateGitHubEnterpriseServerIntegrationDetail: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "appInstallation" in value:
        import capo_inspector2.types.update_git_hub_enterprise_server_app_installation_detail

        return {
            "appInstallation": capo_inspector2.types.update_git_hub_enterprise_server_app_installation_detail.serialize_json(
                value["appInstallation"]
            )
        }
    elif "appRegistration" in value:
        import capo_inspector2.types.git_hub_enterprise_server_app_registration_detail

        return {
            "appRegistration": capo_inspector2.types.git_hub_enterprise_server_app_registration_detail.serialize_json(
                value["appRegistration"]
            )
        }
    else:
        raise SerializationError(
            "UpdateGitHubEnterpriseServerIntegrationDetail: no variant present"
        )


def deserialize_json(data: dict) -> UpdateGitHubEnterpriseServerIntegrationDetail:
    if data.get("appInstallation") is not None:
        import capo_inspector2.types.update_git_hub_enterprise_server_app_installation_detail

        return {
            "appInstallation": capo_inspector2.types.update_git_hub_enterprise_server_app_installation_detail.deserialize_json(
                data["appInstallation"]
            )
        }
    elif data.get("appRegistration") is not None:
        import capo_inspector2.types.git_hub_enterprise_server_app_registration_detail

        return {
            "appRegistration": capo_inspector2.types.git_hub_enterprise_server_app_registration_detail.deserialize_json(
                data["appRegistration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "UpdateGitHubEnterpriseServerIntegrationDetail: no recognized variant key"
        )


def redact_sensitive(
    value: UpdateGitHubEnterpriseServerIntegrationDetail,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "appInstallation" in value:
        import capo_inspector2.types.update_git_hub_enterprise_server_app_installation_detail

        out["appInstallation"] = (
            capo_inspector2.types.update_git_hub_enterprise_server_app_installation_detail.redact_sensitive(
                value["appInstallation"]
            )
        )
    if "appRegistration" in value:
        import capo_inspector2.types.git_hub_enterprise_server_app_registration_detail

        out["appRegistration"] = (
            capo_inspector2.types.git_hub_enterprise_server_app_registration_detail.redact_sensitive(
                value["appRegistration"]
            )
        )
    return out
