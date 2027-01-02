"""Generated from Smithy shape ``com.amazonaws.signin#PermissionStatementSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signin.types.permission_statement_summary

PermissionStatementSummaries: TypeAlias = list[
    "capo_signin.types.permission_statement_summary.PermissionStatementSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PermissionStatementSummaries:
    import capo_signin.types.permission_statement_summary

    out: PermissionStatementSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_signin.types.permission_statement_summary._deserialize_json(item)
        )
    return out
