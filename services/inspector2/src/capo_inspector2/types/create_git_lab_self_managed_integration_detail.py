"""Generated from Smithy shape ``com.amazonaws.inspector2#CreateGitLabSelfManagedIntegrationDetail``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.code_security_integration_vpc_configuration
    import capo_inspector2.types.git_lab_access_token
    import capo_inspector2.types.instance_url


class CreateGitLabSelfManagedIntegrationDetail(TypedDict, closed=True):
    instance_url: "capo_inspector2.types.instance_url.InstanceUrl"
    """<p>The URL of the self-managed GitLab instance.</p>"""
    access_token: "capo_inspector2.types.git_lab_access_token.GitLabAccessToken"
    """<p>The personal access token used to authenticate with the self-managed GitLab instance.</p>"""
    vpc_configuration: NotRequired[
        "capo_inspector2.types.code_security_integration_vpc_configuration.CodeSecurityIntegrationVpcConfiguration"
    ]
    """<p>The VPC configuration used to connect to the self-managed GitLab instance in a private network. For publicly accessible instances, omit this field.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateGitLabSelfManagedIntegrationDetail) -> dict:
    out: dict = {}
    out["instanceUrl"] = value["instance_url"]
    out["accessToken"] = value["access_token"]
    if "vpc_configuration" in value:
        import capo_inspector2.types.code_security_integration_vpc_configuration

        out["vpcConfiguration"] = (
            capo_inspector2.types.code_security_integration_vpc_configuration.serialize_json(
                value["vpc_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateGitLabSelfManagedIntegrationDetail:
    out: CreateGitLabSelfManagedIntegrationDetail = {}  # type: ignore[typeddict-item]
    if data.get("instanceUrl") is not None:
        out["instance_url"] = data["instanceUrl"]
    else:
        out["instance_url"] = ""
    if data.get("accessToken") is not None:
        out["access_token"] = data["accessToken"]
    else:
        out["access_token"] = ""
    if data.get("vpcConfiguration") is not None:
        import capo_inspector2.types.code_security_integration_vpc_configuration

        out["vpc_configuration"] = (
            capo_inspector2.types.code_security_integration_vpc_configuration.deserialize_json(
                data["vpcConfiguration"]
            )
        )
    return out


def redact_sensitive(value: CreateGitLabSelfManagedIntegrationDetail) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "instance_url" in value:
        out["instance_url"] = "*** Sensitive Data Redacted ***"
    if "access_token" in value:
        out["access_token"] = "*** Sensitive Data Redacted ***"
    if "vpc_configuration" in value:
        import capo_inspector2.types.code_security_integration_vpc_configuration

        out["vpc_configuration"] = (
            capo_inspector2.types.code_security_integration_vpc_configuration.redact_sensitive(
                value["vpc_configuration"]
            )
        )
    return out
