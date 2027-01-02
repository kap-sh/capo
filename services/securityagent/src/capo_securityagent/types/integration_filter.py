"""Generated from Smithy shape ``com.amazonaws.securityagent#IntegrationFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_securityagent.errors import SerializationError
from capo_securityagent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_securityagent.types.provider
    import capo_securityagent.types.provider_type


class IntegrationFilterProviderMember(TypedDict, closed=True):
    provider: "capo_securityagent.types.provider.Provider"


class IntegrationFilterProviderTypeMember(TypedDict, closed=True):
    providerType: "capo_securityagent.types.provider_type.ProviderType"


IntegrationFilter: TypeAlias = (
    IntegrationFilterProviderMember
    | IntegrationFilterProviderTypeMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: IntegrationFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IntegrationFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "provider" in value:
        import capo_securityagent.types.provider

        return {
            "provider": capo_securityagent.types.provider._serialize_json(
                value["provider"]
            )
        }
    elif "providerType" in value:
        import capo_securityagent.types.provider_type

        return {
            "providerType": capo_securityagent.types.provider_type._serialize_json(
                value["providerType"]
            )
        }
    else:
        raise SerializationError("IntegrationFilter: no variant present")
