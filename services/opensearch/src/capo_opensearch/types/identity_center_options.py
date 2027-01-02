"""Generated from Smithy shape ``com.amazonaws.opensearch#IdentityCenterOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.identity_center_application_arn
    import capo_opensearch.types.identity_center_instance_arn
    import capo_opensearch.types.identity_store_id
    import capo_opensearch.types.region
    import capo_opensearch.types.roles_key_id_c_option
    import capo_opensearch.types.subject_key_id_c_option


class IdentityCenterOptions(TypedDict, closed=True):
    enabled_api_access: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Indicates whether IAM Identity Center is enabled for the application.</p>"""
    identity_center_instance_arn: NotRequired[
        "capo_opensearch.types.identity_center_instance_arn.IdentityCenterInstanceARN"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM Identity Center instance.</p>"""
    identity_center_instance_region: NotRequired["capo_opensearch.types.region.Region"]
    """<p>The Region of the IAM Identity Center instance.</p>"""
    subject_key: NotRequired[
        "capo_opensearch.types.subject_key_id_c_option.SubjectKeyIdCOption"
    ]
    """<p>Specifies the attribute that contains the subject identifier (such as username, user ID, or email) in IAM Identity Center.</p>"""
    roles_key: NotRequired[
        "capo_opensearch.types.roles_key_id_c_option.RolesKeyIdCOption"
    ]
    """<p>Specifies the attribute that contains the backend role identifier (such as group name or group ID) in IAM Identity Center.</p>"""
    identity_center_application_arn: NotRequired[
        "capo_opensearch.types.identity_center_application_arn.IdentityCenterApplicationARN"
    ]
    """<p>The ARN of the IAM Identity Center application that integrates with Amazon OpenSearch Service.</p>"""
    identity_store_id: NotRequired[
        "capo_opensearch.types.identity_store_id.IdentityStoreId"
    ]
    """<p>The identifier of the IAM Identity Store.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IdentityCenterOptions:
    out: IdentityCenterOptions = {}  # type: ignore[typeddict-item]
    if data.get("EnabledAPIAccess") is not None:
        out["enabled_api_access"] = data["EnabledAPIAccess"]
    if data.get("IdentityCenterInstanceARN") is not None:
        out["identity_center_instance_arn"] = data["IdentityCenterInstanceARN"]
    if data.get("IdentityCenterInstanceRegion") is not None:
        out["identity_center_instance_region"] = data["IdentityCenterInstanceRegion"]
    if data.get("SubjectKey") is not None:
        import capo_opensearch.types.subject_key_id_c_option

        out["subject_key"] = (
            capo_opensearch.types.subject_key_id_c_option._deserialize_json(
                data["SubjectKey"]
            )
        )
    if data.get("RolesKey") is not None:
        import capo_opensearch.types.roles_key_id_c_option

        out["roles_key"] = (
            capo_opensearch.types.roles_key_id_c_option._deserialize_json(
                data["RolesKey"]
            )
        )
    if data.get("IdentityCenterApplicationARN") is not None:
        out["identity_center_application_arn"] = data["IdentityCenterApplicationARN"]
    if data.get("IdentityStoreId") is not None:
        out["identity_store_id"] = data["IdentityStoreId"]
    return out
