"""Generated from Smithy shape ``com.amazonaws.securityhub#Policy``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_securityhub.errors import DeserializationError, SerializationError
from capo_securityhub.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_securityhub.types.security_hub_policy


class PolicySecurityHubMember(TypedDict, closed=True):
    SecurityHub: "capo_securityhub.types.security_hub_policy.SecurityHubPolicy"


Policy: TypeAlias = PolicySecurityHubMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: Policy) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Policy: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "SecurityHub" in value:
        import capo_securityhub.types.security_hub_policy

        return {
            "SecurityHub": capo_securityhub.types.security_hub_policy._serialize_json(
                value["SecurityHub"]
            )
        }
    else:
        raise SerializationError("Policy: no variant present")


def _deserialize_json(data: dict) -> Policy:
    if data.get("SecurityHub") is not None:
        import capo_securityhub.types.security_hub_policy

        return {
            "SecurityHub": capo_securityhub.types.security_hub_policy._deserialize_json(
                data["SecurityHub"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Policy: no recognized variant key")
