"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#UpdateSpaceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.arn
    import capo_cloudwatchomni.types.encryption_configuration
    import capo_cloudwatchomni.types.space_id
    import capo_cloudwatchomni.types.space_identity_center_configuration


class UpdateSpaceInput(TypedDict, closed=True):
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The unique ID of the space to update."""
    identity_center_configuration: NotRequired[
        "capo_cloudwatchomni.types.space_identity_center_configuration.SpaceIdentityCenterConfiguration"
    ]
    """Identity Center settings for this space. Omit to leave the configuration unchanged."""
    name: NotRequired["str"]
    """A new name for the space. Omit to leave unchanged. Must be 3-64 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens."""
    agent_core_evaluation_role_arn: NotRequired["capo_cloudwatchomni.types.arn.Arn"]
    """The ARN of the IAM role used by AgentCore online evaluation. Must be in the caller's account. Omit if the space does not use AgentCore online evaluation."""
    encryption_configuration: NotRequired[
        "capo_cloudwatchomni.types.encryption_configuration.EncryptionConfiguration"
    ]
    """How to encrypt the space's data at rest. Omit to leave encryption unchanged. Pass `encryptionStrategy` AWS_OWNED to stop using a customer managed key and revert to service owned encryption."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateSpaceInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    if "identity_center_configuration" in value:
        import capo_cloudwatchomni.types.space_identity_center_configuration

        out["identityCenterConfiguration"] = (
            capo_cloudwatchomni.types.space_identity_center_configuration._serialize_cbor(
                value["identity_center_configuration"]
            )
        )
    if "name" in value:
        out["name"] = value["name"]
    if "agent_core_evaluation_role_arn" in value:
        out["agentCoreEvaluationRoleArn"] = value["agent_core_evaluation_role_arn"]
    if "encryption_configuration" in value:
        import capo_cloudwatchomni.types.encryption_configuration

        out["encryptionConfiguration"] = (
            capo_cloudwatchomni.types.encryption_configuration._serialize_cbor(
                value["encryption_configuration"]
            )
        )
    return out
