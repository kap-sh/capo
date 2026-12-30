"""Generated from Smithy shape ``com.amazonaws.signin#PolicyStatements``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signin.types.policy_statement

PolicyStatements: TypeAlias = list["capo_signin.types.policy_statement.PolicyStatement"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> PolicyStatements:
    import capo_signin.types.policy_statement

    out: PolicyStatements = []
    for item in data:
        if item is None:
            continue
        out.append(capo_signin.types.policy_statement.deserialize_json(item))
    return out
