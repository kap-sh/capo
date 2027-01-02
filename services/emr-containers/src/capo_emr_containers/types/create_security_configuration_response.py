"""Generated from Smithy shape ``com.amazonaws.emrcontainers#CreateSecurityConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.resource_id_string
    import capo_emr_containers.types.resource_name_string
    import capo_emr_containers.types.security_configuration_arn


class CreateSecurityConfigurationResponse(TypedDict, closed=True):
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


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSecurityConfigurationResponse:
    out: CreateSecurityConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
