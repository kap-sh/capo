"""Generated from Smithy shape ``com.amazonaws.connect#DisassociateSecurityProfilesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.entity_arn
    import capo_connect.types.entity_type
    import capo_connect.types.instance_id
    import capo_connect.types.security_profiles


class DisassociateSecurityProfilesRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p> The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon Resource Name (ARN) of the instance. </p>"""
    security_profiles: "capo_connect.types.security_profiles.SecurityProfiles"
    """<p> List of Security Profile Object. </p>"""
    entity_type: "capo_connect.types.entity_type.EntityType"
    """<p> Only supported type is AI_AGENT. </p>"""
    entity_arn: "capo_connect.types.entity_arn.EntityArn"
    """<p> ARN of a Q in Connect AI Agent. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateSecurityProfilesRequest) -> dict:
    out: dict = {}
    import capo_connect.types.security_profiles

    out["SecurityProfiles"] = capo_connect.types.security_profiles._serialize_json(
        value["security_profiles"]
    )
    import capo_connect.types.entity_type

    out["EntityType"] = capo_connect.types.entity_type._serialize_json(
        value["entity_type"]
    )
    out["EntityArn"] = value["entity_arn"]
    return out
