"""Generated from Smithy shape ``com.amazonaws.continuum#PolicyListEntry``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_continuum.errors import DeserializationError, SerializationError
from capo_continuum.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_continuum.types.managed_policy_summary
    import capo_continuum.types.policy_summary


class PolicyListEntryPolicyMember(TypedDict, closed=True):
    policy: "capo_continuum.types.policy_summary.PolicySummary"


class PolicyListEntryManagedPolicyMember(TypedDict, closed=True):
    managedPolicy: "capo_continuum.types.managed_policy_summary.ManagedPolicySummary"


PolicyListEntry: TypeAlias = (
    PolicyListEntryPolicyMember
    | PolicyListEntryManagedPolicyMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: PolicyListEntry) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PolicyListEntry: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "policy" in value:
        import capo_continuum.types.policy_summary

        return {
            "policy": capo_continuum.types.policy_summary.serialize_json(
                value["policy"]
            )
        }
    elif "managedPolicy" in value:
        import capo_continuum.types.managed_policy_summary

        return {
            "managedPolicy": capo_continuum.types.managed_policy_summary.serialize_json(
                value["managedPolicy"]
            )
        }
    else:
        raise SerializationError("PolicyListEntry: no variant present")


def deserialize_json(data: dict) -> PolicyListEntry:
    if data.get("policy") is not None:
        import capo_continuum.types.policy_summary

        return {
            "policy": capo_continuum.types.policy_summary.deserialize_json(
                data["policy"]
            )
        }
    elif data.get("managedPolicy") is not None:
        import capo_continuum.types.managed_policy_summary

        return {
            "managedPolicy": capo_continuum.types.managed_policy_summary.deserialize_json(
                data["managedPolicy"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PolicyListEntry: no recognized variant key")
