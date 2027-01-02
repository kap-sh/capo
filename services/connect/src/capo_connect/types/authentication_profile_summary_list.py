"""Generated from Smithy shape ``com.amazonaws.connect#AuthenticationProfileSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.authentication_profile_summary

AuthenticationProfileSummaryList: TypeAlias = list[
    "capo_connect.types.authentication_profile_summary.AuthenticationProfileSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AuthenticationProfileSummaryList:
    import capo_connect.types.authentication_profile_summary

    out: AuthenticationProfileSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.authentication_profile_summary._deserialize_json(item)
        )
    return out
