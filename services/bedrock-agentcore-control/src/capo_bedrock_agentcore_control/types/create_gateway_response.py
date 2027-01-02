"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CreateGatewayResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.authorizer_configuration
    import capo_bedrock_agentcore_control.types.authorizer_type
    import capo_bedrock_agentcore_control.types.custom_transform_configuration
    import capo_bedrock_agentcore_control.types.date_timestamp
    import capo_bedrock_agentcore_control.types.domain_override
    import capo_bedrock_agentcore_control.types.exception_level
    import capo_bedrock_agentcore_control.types.gateway_arn
    import capo_bedrock_agentcore_control.types.gateway_description
    import capo_bedrock_agentcore_control.types.gateway_id
    import capo_bedrock_agentcore_control.types.gateway_interceptor_configurations
    import capo_bedrock_agentcore_control.types.gateway_name
    import capo_bedrock_agentcore_control.types.gateway_policy_engine_configuration
    import capo_bedrock_agentcore_control.types.gateway_protocol_configuration
    import capo_bedrock_agentcore_control.types.gateway_protocol_type
    import capo_bedrock_agentcore_control.types.gateway_status
    import capo_bedrock_agentcore_control.types.gateway_url
    import capo_bedrock_agentcore_control.types.kms_key_arn
    import capo_bedrock_agentcore_control.types.role_arn
    import capo_bedrock_agentcore_control.types.status_reasons
    import capo_bedrock_agentcore_control.types.waf_configuration
    import capo_bedrock_agentcore_control.types.web_acl_arn
    import capo_bedrock_agentcore_control.types.workload_identity_details
    import capo_bedrock_agentcore_control.types.workload_identity_template_arn


class CreateGatewayResponse(TypedDict, closed=True):
    gateway_arn: "capo_bedrock_agentcore_control.types.gateway_arn.GatewayArn"
    """<p>The Amazon Resource Name (ARN) of the created gateway.</p>"""
    gateway_id: "capo_bedrock_agentcore_control.types.gateway_id.GatewayId"
    """<p>The unique identifier of the created gateway.</p>"""
    gateway_url: NotRequired[
        "capo_bedrock_agentcore_control.types.gateway_url.GatewayUrl"
    ]
    """<p>The URL endpoint for the created gateway.</p>"""
    created_at: "capo_bedrock_agentcore_control.types.date_timestamp.DateTimestamp"
    """<p>The timestamp when the gateway was created.</p>"""
    updated_at: "capo_bedrock_agentcore_control.types.date_timestamp.DateTimestamp"
    """<p>The timestamp when the gateway was last updated.</p>"""
    status: "capo_bedrock_agentcore_control.types.gateway_status.GatewayStatus"
    """<p>The current status of the gateway.</p>"""
    status_reasons: NotRequired[
        "capo_bedrock_agentcore_control.types.status_reasons.StatusReasons"
    ]
    """<p>The reasons for the current status of the gateway.</p>"""
    name: "capo_bedrock_agentcore_control.types.gateway_name.GatewayName"
    """<p>The name of the gateway.</p>"""
    description: NotRequired[
        "capo_bedrock_agentcore_control.types.gateway_description.GatewayDescription"
    ]
    """<p>The description of the gateway.</p>"""
    role_arn: NotRequired["capo_bedrock_agentcore_control.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role associated with the gateway.</p>"""
    protocol_type: (
        "capo_bedrock_agentcore_control.types.gateway_protocol_type.GatewayProtocolType"
    )
    """<p>The protocol type of the gateway.</p>"""
    protocol_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.gateway_protocol_configuration.GatewayProtocolConfiguration"
    ]
    """<p>The configuration settings for the protocol used by the gateway.</p>"""
    authorizer_type: (
        "capo_bedrock_agentcore_control.types.authorizer_type.AuthorizerType"
    )
    """<p>The type of authorizer used by the gateway.</p>"""
    authorizer_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.authorizer_configuration.AuthorizerConfiguration"
    ]
    """<p>The authorizer configuration for the created gateway.</p>"""
    kms_key_arn: NotRequired[
        "capo_bedrock_agentcore_control.types.kms_key_arn.KmsKeyArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the KMS key used to encrypt data associated with the gateway.</p>"""
    custom_transform_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.custom_transform_configuration.CustomTransformConfiguration"
    ]
    """<p>The custom transformation configuration for the gateway. This configuration defines how the gateway transforms requests and responses.</p>"""
    interceptor_configurations: NotRequired[
        "capo_bedrock_agentcore_control.types.gateway_interceptor_configurations.GatewayInterceptorConfigurations"
    ]
    """<p>The list of interceptor configurations for the created gateway.</p>"""
    policy_engine_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.gateway_policy_engine_configuration.GatewayPolicyEngineConfiguration"
    ]
    """<p>The policy engine configuration for the created gateway.</p>"""
    workload_identity_details: NotRequired[
        "capo_bedrock_agentcore_control.types.workload_identity_details.WorkloadIdentityDetails"
    ]
    """<p>The workload identity details for the created gateway.</p>"""
    exception_level: NotRequired[
        "capo_bedrock_agentcore_control.types.exception_level.ExceptionLevel"
    ]
    """<p>The level of detail in error messages returned when invoking the gateway.</p> <ul> <li> <p>If the value is <code>DEBUG</code>, granular exception messages are returned to help a user debug the gateway.</p> </li> <li> <p>If the value is omitted, a generic error message is returned to the end user.</p> </li> </ul>"""
    web_acl_arn: NotRequired[
        "capo_bedrock_agentcore_control.types.web_acl_arn.WebAclArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services WAF web ACL associated with the gateway.</p>"""
    waf_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.waf_configuration.WafConfiguration"
    ]
    """<p>The Amazon Web Services WAF configuration for the gateway.</p>"""
    domain_override: NotRequired[
        "capo_bedrock_agentcore_control.types.domain_override.DomainOverride"
    ]
    """<p>The public domain names that the gateway advertises in its OAuth discovery URLs instead of the inbound Host header.</p>"""
    workload_identity_template_arn: NotRequired[
        "capo_bedrock_agentcore_control.types.workload_identity_template_arn.WorkloadIdentityTemplateArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM workload identity template for the gateway. The template defines the workload identity format of the gateway and grants permission for the gateway to render the workload identity.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateGatewayResponse:
    out: CreateGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("gatewayArn") is not None:
        out["gateway_arn"] = data["gatewayArn"]
    else:
        out["gateway_arn"] = ""
    if data.get("gatewayId") is not None:
        out["gateway_id"] = data["gatewayId"]
    else:
        out["gateway_id"] = ""
    if data.get("gatewayUrl") is not None:
        out["gateway_url"] = data["gatewayUrl"]
    if data.get("createdAt") is not None:
        import capo_bedrock_agentcore_control.types.date_timestamp

        out["created_at"] = (
            capo_bedrock_agentcore_control.types.date_timestamp._deserialize_json(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_bedrock_agentcore_control.types.date_timestamp

        out["updated_at"] = (
            capo_bedrock_agentcore_control.types.date_timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("status") is not None:
        import capo_bedrock_agentcore_control.types.gateway_status

        out["status"] = (
            capo_bedrock_agentcore_control.types.gateway_status._deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_bedrock_agentcore_control.types.gateway_status.GatewayStatus", ""
        )
    if data.get("statusReasons") is not None:
        import capo_bedrock_agentcore_control.types.status_reasons

        out["status_reasons"] = (
            capo_bedrock_agentcore_control.types.status_reasons._deserialize_json(
                data["statusReasons"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("protocolType") is not None:
        import capo_bedrock_agentcore_control.types.gateway_protocol_type

        out["protocol_type"] = (
            capo_bedrock_agentcore_control.types.gateway_protocol_type._deserialize_json(
                data["protocolType"]
            )
        )
    else:
        out["protocol_type"] = "MCP"
    if data.get("protocolConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.gateway_protocol_configuration

        out["protocol_configuration"] = (
            capo_bedrock_agentcore_control.types.gateway_protocol_configuration._deserialize_json(
                data["protocolConfiguration"]
            )
        )
    if data.get("authorizerType") is not None:
        import capo_bedrock_agentcore_control.types.authorizer_type

        out["authorizer_type"] = (
            capo_bedrock_agentcore_control.types.authorizer_type._deserialize_json(
                data["authorizerType"]
            )
        )
    else:
        import typing

        out["authorizer_type"] = typing.cast(
            "capo_bedrock_agentcore_control.types.authorizer_type.AuthorizerType", ""
        )
    if data.get("authorizerConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.authorizer_configuration

        out["authorizer_configuration"] = (
            capo_bedrock_agentcore_control.types.authorizer_configuration._deserialize_json(
                data["authorizerConfiguration"]
            )
        )
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    if data.get("customTransformConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.custom_transform_configuration

        out["custom_transform_configuration"] = (
            capo_bedrock_agentcore_control.types.custom_transform_configuration._deserialize_json(
                data["customTransformConfiguration"]
            )
        )
    if data.get("interceptorConfigurations") is not None:
        import capo_bedrock_agentcore_control.types.gateway_interceptor_configurations

        out["interceptor_configurations"] = (
            capo_bedrock_agentcore_control.types.gateway_interceptor_configurations._deserialize_json(
                data["interceptorConfigurations"]
            )
        )
    if data.get("policyEngineConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.gateway_policy_engine_configuration

        out["policy_engine_configuration"] = (
            capo_bedrock_agentcore_control.types.gateway_policy_engine_configuration._deserialize_json(
                data["policyEngineConfiguration"]
            )
        )
    if data.get("workloadIdentityDetails") is not None:
        import capo_bedrock_agentcore_control.types.workload_identity_details

        out["workload_identity_details"] = (
            capo_bedrock_agentcore_control.types.workload_identity_details._deserialize_json(
                data["workloadIdentityDetails"]
            )
        )
    if data.get("exceptionLevel") is not None:
        import capo_bedrock_agentcore_control.types.exception_level

        out["exception_level"] = (
            capo_bedrock_agentcore_control.types.exception_level._deserialize_json(
                data["exceptionLevel"]
            )
        )
    if data.get("webAclArn") is not None:
        out["web_acl_arn"] = data["webAclArn"]
    if data.get("wafConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.waf_configuration

        out["waf_configuration"] = (
            capo_bedrock_agentcore_control.types.waf_configuration._deserialize_json(
                data["wafConfiguration"]
            )
        )
    if data.get("domainOverride") is not None:
        import capo_bedrock_agentcore_control.types.domain_override

        out["domain_override"] = (
            capo_bedrock_agentcore_control.types.domain_override._deserialize_json(
                data["domainOverride"]
            )
        )
    if data.get("workloadIdentityTemplateArn") is not None:
        out["workload_identity_template_arn"] = data["workloadIdentityTemplateArn"]
    return out


def _redact_sensitive(value: CreateGatewayResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "protocol_configuration" in value:
        import capo_bedrock_agentcore_control.types.gateway_protocol_configuration

        out["protocol_configuration"] = (
            capo_bedrock_agentcore_control.types.gateway_protocol_configuration._redact_sensitive(
                value["protocol_configuration"]
            )
        )
    return out
