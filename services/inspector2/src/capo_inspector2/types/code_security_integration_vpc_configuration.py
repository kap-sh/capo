"""Generated from Smithy shape ``com.amazonaws.inspector2#CodeSecurityIntegrationVpcConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.code_connections_host_arn
    import capo_inspector2.types.security_group_id_list
    import capo_inspector2.types.subnet_id_list
    import capo_inspector2.types.tls_certificate
    import capo_inspector2.types.vpc_endpoint_id
    import capo_inspector2.types.vpc_id


class CodeSecurityIntegrationVpcConfiguration(TypedDict, closed=True):
    vpc_id: "capo_inspector2.types.vpc_id.VpcId"
    """<p>The ID of the VPC that Amazon Inspector connects through to reach the repository provider.</p>"""
    vpc_endpoint_id: "capo_inspector2.types.vpc_endpoint_id.VpcEndpointId"
    """<p>The ID of the VPC endpoint used for the connection.</p>"""
    code_connections_host_arn: NotRequired[
        "capo_inspector2.types.code_connections_host_arn.CodeConnectionsHostArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the AWS CodeConnections host used for the connection.</p>"""
    subnet_ids: NotRequired["capo_inspector2.types.subnet_id_list.SubnetIdList"]
    """<p>The IDs of the subnets used for the connection.</p>"""
    security_groups: NotRequired[
        "capo_inspector2.types.security_group_id_list.SecurityGroupIdList"
    ]
    """<p>The IDs of the security groups used for the connection.</p>"""
    tls_certificate: NotRequired["capo_inspector2.types.tls_certificate.TlsCertificate"]
    """<p>The TLS certificate used to establish a trusted connection to the repository provider.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CodeSecurityIntegrationVpcConfiguration) -> dict:
    out: dict = {}
    out["vpcId"] = value["vpc_id"]
    out["vpcEndpointId"] = value["vpc_endpoint_id"]
    if "code_connections_host_arn" in value:
        out["codeConnectionsHostArn"] = value["code_connections_host_arn"]
    if "subnet_ids" in value:
        import capo_inspector2.types.subnet_id_list

        out["subnetIds"] = capo_inspector2.types.subnet_id_list._serialize_json(
            value["subnet_ids"]
        )
    if "security_groups" in value:
        import capo_inspector2.types.security_group_id_list

        out["securityGroups"] = (
            capo_inspector2.types.security_group_id_list._serialize_json(
                value["security_groups"]
            )
        )
    if "tls_certificate" in value:
        out["tlsCertificate"] = value["tls_certificate"]
    return out


def _deserialize_json(data: dict) -> CodeSecurityIntegrationVpcConfiguration:
    out: CodeSecurityIntegrationVpcConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    else:
        out["vpc_id"] = ""
    if data.get("vpcEndpointId") is not None:
        out["vpc_endpoint_id"] = data["vpcEndpointId"]
    else:
        out["vpc_endpoint_id"] = ""
    if data.get("codeConnectionsHostArn") is not None:
        out["code_connections_host_arn"] = data["codeConnectionsHostArn"]
    if data.get("subnetIds") is not None:
        import capo_inspector2.types.subnet_id_list

        out["subnet_ids"] = capo_inspector2.types.subnet_id_list._deserialize_json(
            data["subnetIds"]
        )
    if data.get("securityGroups") is not None:
        import capo_inspector2.types.security_group_id_list

        out["security_groups"] = (
            capo_inspector2.types.security_group_id_list._deserialize_json(
                data["securityGroups"]
            )
        )
    if data.get("tlsCertificate") is not None:
        out["tls_certificate"] = data["tlsCertificate"]
    return out


def _redact_sensitive(value: CodeSecurityIntegrationVpcConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tls_certificate" in value:
        out["tls_certificate"] = "*** Sensitive Data Redacted ***"
    return out
