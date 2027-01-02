"""Generated from Smithy shape ``com.amazonaws.inspector#ScopeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.scope

ScopeList: TypeAlias = list["capo_inspector.types.scope.Scope"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ScopeList:
    import capo_inspector.types.scope

    out: ScopeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector.types.scope._deserialize_aws_json_1_1(item))
    return out
