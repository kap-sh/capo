"""Generated from Smithy shape ``com.amazonaws.devopsagent#RegisterServiceInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.kms_key_arn
    import capo_devops_agent.types.post_register_service_supported_service
    import capo_devops_agent.types.private_connection_name
    import capo_devops_agent.types.service_details
    import capo_devops_agent.types.service_name_input
    import capo_devops_agent.types.tags


class RegisterServiceInput(TypedDict, closed=True):
    service: "capo_devops_agent.types.post_register_service_supported_service.PostRegisterServiceSupportedService"
    service_details: "capo_devops_agent.types.service_details.ServiceDetails"
    """<p>Service-specific authorization configuration parameters</p>"""
    kms_key_arn: NotRequired["capo_devops_agent.types.kms_key_arn.KmsKeyArn"]
    """<p>The ARN of the AWS Key Management Service (AWS KMS) customer managed key that's used to encrypt resources.</p>"""
    private_connection_name: NotRequired[
        "capo_devops_agent.types.private_connection_name.PrivateConnectionName"
    ]
    """<p>The name of the private connection to use for VPC connectivity.</p>"""
    target_url_private_connection_name: NotRequired[
        "capo_devops_agent.types.private_connection_name.PrivateConnectionName"
    ]
    """<p>The name of the private connection to use for API calls (target URL) only. Cannot be specified when privateConnectionName is provided.</p>"""
    exchange_url_private_connection_name: NotRequired[
        "capo_devops_agent.types.private_connection_name.PrivateConnectionName"
    ]
    """<p>The name of the private connection to use for OAuth token exchange requests only. Cannot be specified when privateConnectionName is provided.</p>"""
    name: NotRequired["capo_devops_agent.types.service_name_input.ServiceNameInput"]
    """<p>The display name for the service registration.</p>"""
    tags: NotRequired["capo_devops_agent.types.tags.Tags"]
    """<p>Tags to add to the Service at registration time.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegisterServiceInput) -> dict:
    out: dict = {}
    import capo_devops_agent.types.service_details

    out["serviceDetails"] = capo_devops_agent.types.service_details._serialize_json(
        value["service_details"]
    )
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    if "private_connection_name" in value:
        out["privateConnectionName"] = value["private_connection_name"]
    if "target_url_private_connection_name" in value:
        out["targetUrlPrivateConnectionName"] = value[
            "target_url_private_connection_name"
        ]
    if "exchange_url_private_connection_name" in value:
        out["exchangeUrlPrivateConnectionName"] = value[
            "exchange_url_private_connection_name"
        ]
    if "name" in value:
        out["name"] = value["name"]
    if "tags" in value:
        import capo_devops_agent.types.tags

        out["tags"] = capo_devops_agent.types.tags._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: RegisterServiceInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "service_details" in value:
        import capo_devops_agent.types.service_details

        out["service_details"] = (
            capo_devops_agent.types.service_details._redact_sensitive(
                value["service_details"]
            )
        )
    return out
