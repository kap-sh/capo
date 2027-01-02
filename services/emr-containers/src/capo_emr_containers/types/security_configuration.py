"""Generated from Smithy shape ``com.amazonaws.emrcontainers#SecurityConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.date
    import capo_emr_containers.types.request_identity_user_arn
    import capo_emr_containers.types.resource_id_string
    import capo_emr_containers.types.resource_name_string
    import capo_emr_containers.types.security_configuration_arn
    import capo_emr_containers.types.security_configuration_data
    import capo_emr_containers.types.tag_map


class SecurityConfiguration(TypedDict, closed=True):
    id: NotRequired["capo_emr_containers.types.resource_id_string.ResourceIdString"]
    """<p>The ID of the security configuration.</p>"""
    name: NotRequired[
        "capo_emr_containers.types.resource_name_string.ResourceNameString"
    ]
    """<p>The name of the security configuration.</p>"""
    arn: NotRequired[
        "capo_emr_containers.types.security_configuration_arn.SecurityConfigurationArn"
    ]
    """<p>The ARN (Amazon Resource Name) of the security configuration.</p>"""
    created_at: NotRequired["capo_emr_containers.types.date.Date"]
    """<p>The date and time that the job run was created.</p>"""
    created_by: NotRequired[
        "capo_emr_containers.types.request_identity_user_arn.RequestIdentityUserArn"
    ]
    """<p>The user who created the job run.</p>"""
    security_configuration_data: NotRequired[
        "capo_emr_containers.types.security_configuration_data.SecurityConfigurationData"
    ]
    """<p>Security configuration inputs for the request.</p>"""
    tags: NotRequired["capo_emr_containers.types.tag_map.TagMap"]
    """<p>The tags to assign to the security configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SecurityConfiguration:
    out: SecurityConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("createdAt") is not None:
        import capo_emr_containers.types.date

        out["created_at"] = capo_emr_containers.types.date._deserialize_json(
            data["createdAt"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("securityConfigurationData") is not None:
        import capo_emr_containers.types.security_configuration_data

        out["security_configuration_data"] = (
            capo_emr_containers.types.security_configuration_data._deserialize_json(
                data["securityConfigurationData"]
            )
        )
    if data.get("tags") is not None:
        import capo_emr_containers.types.tag_map

        out["tags"] = capo_emr_containers.types.tag_map._deserialize_json(data["tags"])
    return out
