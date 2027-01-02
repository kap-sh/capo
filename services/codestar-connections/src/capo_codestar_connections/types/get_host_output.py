"""Generated from Smithy shape ``com.amazonaws.codestarconnections#GetHostOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codestar_connections.types.host_name
    import capo_codestar_connections.types.host_status
    import capo_codestar_connections.types.provider_type
    import capo_codestar_connections.types.url
    import capo_codestar_connections.types.vpc_configuration


class GetHostOutput(TypedDict, closed=True):
    name: NotRequired["capo_codestar_connections.types.host_name.HostName"]
    """<p>The name of the requested host.</p>"""
    status: NotRequired["capo_codestar_connections.types.host_status.HostStatus"]
    """<p>The status of the requested host.</p>"""
    provider_type: NotRequired[
        "capo_codestar_connections.types.provider_type.ProviderType"
    ]
    """<p>The provider type of the requested host, such as GitHub Enterprise Server.</p>"""
    provider_endpoint: NotRequired["capo_codestar_connections.types.url.Url"]
    """<p>The endpoint of the infrastructure represented by the requested host.</p>"""
    vpc_configuration: NotRequired[
        "capo_codestar_connections.types.vpc_configuration.VpcConfiguration"
    ]
    """<p>The VPC configuration of the requested host.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetHostOutput:
    out: GetHostOutput = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("ProviderType") is not None:
        import capo_codestar_connections.types.provider_type

        out["provider_type"] = (
            capo_codestar_connections.types.provider_type._deserialize_aws_json_1_0(
                data["ProviderType"]
            )
        )
    if data.get("ProviderEndpoint") is not None:
        out["provider_endpoint"] = data["ProviderEndpoint"]
    if data.get("VpcConfiguration") is not None:
        import capo_codestar_connections.types.vpc_configuration

        out["vpc_configuration"] = (
            capo_codestar_connections.types.vpc_configuration._deserialize_aws_json_1_0(
                data["VpcConfiguration"]
            )
        )
    return out
