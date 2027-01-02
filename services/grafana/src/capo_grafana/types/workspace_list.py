"""Generated from Smithy shape ``com.amazonaws.grafana#WorkspaceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_grafana.types.workspace_summary

WorkspaceList: TypeAlias = list["capo_grafana.types.workspace_summary.WorkspaceSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkspaceList:
    import capo_grafana.types.workspace_summary

    out: WorkspaceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_grafana.types.workspace_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: WorkspaceList) -> list[Any]:
    import capo_grafana.types.workspace_summary

    return [
        capo_grafana.types.workspace_summary._redact_sensitive(item) for item in value
    ]
