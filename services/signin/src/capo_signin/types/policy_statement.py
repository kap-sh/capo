"""Generated from Smithy shape ``com.amazonaws.signin#PolicyStatement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signin.types.condition_block
    import capo_signin.types.policy_actions
    import capo_signin.types.principal


class PolicyStatement(TypedDict, closed=True):
    effect: NotRequired["str"]
    """Effect of the policy statement (Allow/Deny)"""
    principal: NotRequired["capo_signin.types.principal.Principal"]
    """Principal the statement applies to"""
    action: NotRequired["capo_signin.types.policy_actions.PolicyActions"]
    """Actions the statement controls"""
    resource: NotRequired["str"]
    """Resource the statement applies to"""
    condition: NotRequired["capo_signin.types.condition_block.ConditionBlock"]
    """Condition block for the statement"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PolicyStatement:
    out: PolicyStatement = {}  # type: ignore[typeddict-item]
    if data.get("Effect") is not None:
        out["effect"] = data["Effect"]
    if data.get("Principal") is not None:
        import capo_signin.types.principal

        out["principal"] = capo_signin.types.principal._deserialize_json(
            data["Principal"]
        )
    if data.get("Action") is not None:
        import capo_signin.types.policy_actions

        out["action"] = capo_signin.types.policy_actions._deserialize_json(
            data["Action"]
        )
    if data.get("Resource") is not None:
        out["resource"] = data["Resource"]
    if data.get("Condition") is not None:
        import capo_signin.types.condition_block

        out["condition"] = capo_signin.types.condition_block._deserialize_json(
            data["Condition"]
        )
    return out
