"""Generated from Smithy shape ``com.amazonaws.inspector2#CreateGitHubEnterpriseIntegrationDetail``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.code_security_integration_vpc_configuration
    import capo_inspector2.types.instance_url


class CreateGitHubEnterpriseIntegrationDetail(TypedDict, closed=True):
    instance_url: "capo_inspector2.types.instance_url.InstanceUrl"
    """<p>The URL of the GitHub Enterprise Server instance.</p>"""
    vpc_configuration: NotRequired[
        "capo_inspector2.types.code_security_integration_vpc_configuration.CodeSecurityIntegrationVpcConfiguration"
    ]
    """<p>The VPC configuration used to connect to the GitHub Enterprise Server instance in a private network. For publicly accessible instances, omit this field.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateGitHubEnterpriseIntegrationDetail) -> dict:
    out: dict = {}
    out["instanceUrl"] = value["instance_url"]
    if "vpc_configuration" in value:
        import capo_inspector2.types.code_security_integration_vpc_configuration

        out["vpcConfiguration"] = (
            capo_inspector2.types.code_security_integration_vpc_configuration.serialize_json(
                value["vpc_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateGitHubEnterpriseIntegrationDetail:
    out: CreateGitHubEnterpriseIntegrationDetail = {}  # type: ignore[typeddict-item]
    if data.get("instanceUrl") is not None:
        out["instance_url"] = data["instanceUrl"]
    else:
        out["instance_url"] = ""
    if data.get("vpcConfiguration") is not None:
        import capo_inspector2.types.code_security_integration_vpc_configuration

        out["vpc_configuration"] = (
            capo_inspector2.types.code_security_integration_vpc_configuration.deserialize_json(
                data["vpcConfiguration"]
            )
        )
    return out


def redact_sensitive(value: CreateGitHubEnterpriseIntegrationDetail) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "instance_url" in value:
        out["instance_url"] = "*** Sensitive Data Redacted ***"
    if "vpc_configuration" in value:
        import capo_inspector2.types.code_security_integration_vpc_configuration

        out["vpc_configuration"] = (
            capo_inspector2.types.code_security_integration_vpc_configuration.redact_sensitive(
                value["vpc_configuration"]
            )
        )
    return out
