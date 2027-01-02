"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedQueryMemberOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_query_single_member_output

ProtectedQueryMemberOutputList: TypeAlias = list[
    "capo_cleanrooms.types.protected_query_single_member_output.ProtectedQuerySingleMemberOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProtectedQueryMemberOutputList:
    import capo_cleanrooms.types.protected_query_single_member_output

    out: ProtectedQueryMemberOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.protected_query_single_member_output._deserialize_json(
                item
            )
        )
    return out
