"""Generated from Smithy shape ``com.amazonaws.configservice#Scope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.base_resource_id
    import capo_config_service.types.compliance_resource_types
    import capo_config_service.types.service_principals
    import capo_config_service.types.string_with_char_limit128
    import capo_config_service.types.string_with_char_limit256


class Scope(TypedDict, closed=True):
    compliance_resource_types: NotRequired[
        "capo_config_service.types.compliance_resource_types.ComplianceResourceTypes"
    ]
    """<p>The resource types of only those Amazon Web Services resources that you want to trigger an evaluation for the rule. You can only specify one type if you also specify a resource ID for <code>ComplianceResourceId</code>.</p>"""
    tag_key: NotRequired[
        "capo_config_service.types.string_with_char_limit128.StringWithCharLimit128"
    ]
    """<p>The tag key that is applied to only those Amazon Web Services resources that you want to trigger an evaluation for the rule.</p>"""
    tag_value: NotRequired[
        "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
    ]
    """<p>The tag value applied to only those Amazon Web Services resources that you want to trigger an evaluation for the rule. If you specify a value for <code>TagValue</code>, you must also specify a value for <code>TagKey</code>.</p>"""
    compliance_resource_id: NotRequired[
        "capo_config_service.types.base_resource_id.BaseResourceId"
    ]
    """<p>The ID of the only Amazon Web Services resource that you want to trigger an evaluation for the rule. If you specify a resource ID, you must specify one resource type for <code>ComplianceResourceTypes</code>.</p>"""
    service_principals: NotRequired[
        "capo_config_service.types.service_principals.ServicePrincipals"
    ]
    """<p>The service principals of the Amazon Web Services services for the rule.</p> <note> <p>The field is populated only if the service-linked rule is created by a service. The field is empty if you create your own rule.</p> </note>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Scope) -> dict:
    out: dict = {}
    if "compliance_resource_types" in value:
        import capo_config_service.types.compliance_resource_types

        out["ComplianceResourceTypes"] = (
            capo_config_service.types.compliance_resource_types._serialize_aws_json_1_1(
                value["compliance_resource_types"]
            )
        )
    if "tag_key" in value:
        out["TagKey"] = value["tag_key"]
    if "tag_value" in value:
        out["TagValue"] = value["tag_value"]
    if "compliance_resource_id" in value:
        out["ComplianceResourceId"] = value["compliance_resource_id"]
    if "service_principals" in value:
        import capo_config_service.types.service_principals

        out["ServicePrincipals"] = (
            capo_config_service.types.service_principals._serialize_aws_json_1_1(
                value["service_principals"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> Scope:
    out: Scope = {}  # type: ignore[typeddict-item]
    if data.get("ComplianceResourceTypes") is not None:
        import capo_config_service.types.compliance_resource_types

        out["compliance_resource_types"] = (
            capo_config_service.types.compliance_resource_types._deserialize_aws_json_1_1(
                data["ComplianceResourceTypes"]
            )
        )
    if data.get("TagKey") is not None:
        out["tag_key"] = data["TagKey"]
    if data.get("TagValue") is not None:
        out["tag_value"] = data["TagValue"]
    if data.get("ComplianceResourceId") is not None:
        out["compliance_resource_id"] = data["ComplianceResourceId"]
    if data.get("ServicePrincipals") is not None:
        import capo_config_service.types.service_principals

        out["service_principals"] = (
            capo_config_service.types.service_principals._deserialize_aws_json_1_1(
                data["ServicePrincipals"]
            )
        )
    return out
