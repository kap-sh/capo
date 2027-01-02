"""Generated from Smithy shape ``com.amazonaws.codestarconnections#SyncBlockerContextList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codestar_connections.types.sync_blocker_context

SyncBlockerContextList: TypeAlias = list[
    "capo_codestar_connections.types.sync_blocker_context.SyncBlockerContext"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SyncBlockerContextList:
    import capo_codestar_connections.types.sync_blocker_context

    out: SyncBlockerContextList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codestar_connections.types.sync_blocker_context._deserialize_aws_json_1_0(
                item
            )
        )
    return out
