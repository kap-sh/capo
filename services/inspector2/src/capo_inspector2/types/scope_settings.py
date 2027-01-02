"""Generated from Smithy shape ``com.amazonaws.inspector2#ScopeSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.project_selection_scope


class ScopeSettings(TypedDict, closed=True):
    project_selection_scope: NotRequired[
        "capo_inspector2.types.project_selection_scope.ProjectSelectionScope"
    ]
    """<p>The scope of projects to be selected for scanning within the integrated repositories. Setting the value to <code>ALL</code> applies the scope settings to all existing and future projects imported into Amazon Inspector.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScopeSettings) -> dict:
    out: dict = {}
    if "project_selection_scope" in value:
        import capo_inspector2.types.project_selection_scope

        out["projectSelectionScope"] = (
            capo_inspector2.types.project_selection_scope._serialize_json(
                value["project_selection_scope"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ScopeSettings:
    out: ScopeSettings = {}  # type: ignore[typeddict-item]
    if data.get("projectSelectionScope") is not None:
        import capo_inspector2.types.project_selection_scope

        out["project_selection_scope"] = (
            capo_inspector2.types.project_selection_scope._deserialize_json(
                data["projectSelectionScope"]
            )
        )
    return out
