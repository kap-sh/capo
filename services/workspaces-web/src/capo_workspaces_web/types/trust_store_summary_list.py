"""Generated from Smithy shape ``com.amazonaws.workspacesweb#TrustStoreSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.trust_store_summary

TrustStoreSummaryList: TypeAlias = list[
    "capo_workspaces_web.types.trust_store_summary.TrustStoreSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrustStoreSummaryList:
    import capo_workspaces_web.types.trust_store_summary

    out: TrustStoreSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_web.types.trust_store_summary._deserialize_json(item)
        )
    return out
