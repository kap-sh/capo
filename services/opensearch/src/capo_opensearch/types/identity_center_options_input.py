"""Generated from Smithy shape ``com.amazonaws.opensearch#IdentityCenterOptionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.identity_center_instance_arn
    import capo_opensearch.types.region
    import capo_opensearch.types.roles_key_id_c_option
    import capo_opensearch.types.subject_key_id_c_option


class IdentityCenterOptionsInput(TypedDict, closed=True):
    enabled_api_access: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Indicates whether IAM Identity Center is enabled for API access in Amazon OpenSearch Service.</p>"""
    identity_center_instance_arn: NotRequired[
        "capo_opensearch.types.identity_center_instance_arn.IdentityCenterInstanceARN"
    ]
    """<p>The ARN of the IAM Identity Center instance used to create an OpenSearch UI application that uses IAM Identity Center for authentication.</p>"""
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


# --- restJson1 ser/de ---
def _serialize_json(value: IdentityCenterOptionsInput) -> dict:
    out: dict = {}
    if "enabled_api_access" in value:
        out["EnabledAPIAccess"] = value["enabled_api_access"]
    if "identity_center_instance_arn" in value:
        out["IdentityCenterInstanceARN"] = value["identity_center_instance_arn"]
    if "identity_center_instance_region" in value:
        out["IdentityCenterInstanceRegion"] = value["identity_center_instance_region"]
    if "subject_key" in value:
        import capo_opensearch.types.subject_key_id_c_option

        out["SubjectKey"] = (
            capo_opensearch.types.subject_key_id_c_option._serialize_json(
                value["subject_key"]
            )
        )
    if "roles_key" in value:
        import capo_opensearch.types.roles_key_id_c_option

        out["RolesKey"] = capo_opensearch.types.roles_key_id_c_option._serialize_json(
            value["roles_key"]
        )
    return out
