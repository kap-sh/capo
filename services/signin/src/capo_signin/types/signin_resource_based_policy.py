"""Generated from Smithy shape ``com.amazonaws.signin#SigninResourceBasedPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signin.types.policy_statements


class SigninResourceBasedPolicy(TypedDict, closed=True):
    version: NotRequired["str"]
    """Policy version"""
    statement: NotRequired["capo_signin.types.policy_statements.PolicyStatements"]
    """Policy statements"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SigninResourceBasedPolicy:
    out: SigninResourceBasedPolicy = {}  # type: ignore[typeddict-item]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("Statement") is not None:
        import capo_signin.types.policy_statements

        out["statement"] = capo_signin.types.policy_statements._deserialize_json(
            data["Statement"]
        )
    return out
