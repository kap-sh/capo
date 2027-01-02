"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#PolicyEventMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError
from capo_resiliencehubv2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.policy_attached_to_service_metadata
    import capo_resiliencehubv2.types.policy_deleted_metadata
    import capo_resiliencehubv2.types.policy_detached_from_service_metadata
    import capo_resiliencehubv2.types.policy_sharing_revoked_metadata


class PolicyEventMetadataPolicyAttachedToServiceMember(TypedDict, closed=True):
    policyAttachedToService: "capo_resiliencehubv2.types.policy_attached_to_service_metadata.PolicyAttachedToServiceMetadata"


class PolicyEventMetadataPolicyDetachedFromServiceMember(TypedDict, closed=True):
    policyDetachedFromService: "capo_resiliencehubv2.types.policy_detached_from_service_metadata.PolicyDetachedFromServiceMetadata"


class PolicyEventMetadataPolicySharingRevokedMember(TypedDict, closed=True):
    policySharingRevoked: "capo_resiliencehubv2.types.policy_sharing_revoked_metadata.PolicySharingRevokedMetadata"


class PolicyEventMetadataPolicyDeletedMember(TypedDict, closed=True):
    policyDeleted: (
        "capo_resiliencehubv2.types.policy_deleted_metadata.PolicyDeletedMetadata"
    )


PolicyEventMetadata: TypeAlias = (
    PolicyEventMetadataPolicyAttachedToServiceMember
    | PolicyEventMetadataPolicyDetachedFromServiceMember
    | PolicyEventMetadataPolicySharingRevokedMember
    | PolicyEventMetadataPolicyDeletedMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PolicyEventMetadata:
    if data.get("policyAttachedToService") is not None:
        import capo_resiliencehubv2.types.policy_attached_to_service_metadata

        return {
            "policyAttachedToService": capo_resiliencehubv2.types.policy_attached_to_service_metadata._deserialize_json(
                data["policyAttachedToService"]
            )
        }
    elif data.get("policyDetachedFromService") is not None:
        import capo_resiliencehubv2.types.policy_detached_from_service_metadata

        return {
            "policyDetachedFromService": capo_resiliencehubv2.types.policy_detached_from_service_metadata._deserialize_json(
                data["policyDetachedFromService"]
            )
        }
    elif data.get("policySharingRevoked") is not None:
        import capo_resiliencehubv2.types.policy_sharing_revoked_metadata

        return {
            "policySharingRevoked": capo_resiliencehubv2.types.policy_sharing_revoked_metadata._deserialize_json(
                data["policySharingRevoked"]
            )
        }
    elif data.get("policyDeleted") is not None:
        import capo_resiliencehubv2.types.policy_deleted_metadata

        return {
            "policyDeleted": capo_resiliencehubv2.types.policy_deleted_metadata._deserialize_json(
                data["policyDeleted"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PolicyEventMetadata: no recognized variant key")
