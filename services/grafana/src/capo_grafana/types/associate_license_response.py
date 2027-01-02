"""Generated from Smithy shape ``com.amazonaws.grafana#AssociateLicenseResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_grafana.errors import DeserializationError

if TYPE_CHECKING:
    import capo_grafana.types.workspace_description


class AssociateLicenseResponse(TypedDict, closed=True):
    workspace: "capo_grafana.types.workspace_description.WorkspaceDescription"
    """<p>A structure containing data about the workspace.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateLicenseResponse:
    out: AssociateLicenseResponse = {}  # type: ignore[typeddict-item]
    if data.get("workspace") is not None:
        import capo_grafana.types.workspace_description

        out["workspace"] = capo_grafana.types.workspace_description._deserialize_json(
            data["workspace"]
        )
    else:
        raise DeserializationError("AssociateLicenseResponse.workspace required")
    return out


def _redact_sensitive(value: AssociateLicenseResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "workspace" in value:
        import capo_grafana.types.workspace_description

        out["workspace"] = capo_grafana.types.workspace_description._redact_sensitive(
            value["workspace"]
        )
    return out
