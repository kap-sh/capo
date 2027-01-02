"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetWorkflowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.latest_version_references
    import capo_imagebuilder.types.workflow


class GetWorkflowResponse(TypedDict, closed=True):
    workflow: NotRequired["capo_imagebuilder.types.workflow.Workflow"]
    """<p>The workflow resource specified in the request.</p>"""
    latest_version_references: NotRequired[
        "capo_imagebuilder.types.latest_version_references.LatestVersionReferences"
    ]
    """<p>A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWorkflowResponse:
    out: GetWorkflowResponse = {}  # type: ignore[typeddict-item]
    if data.get("workflow") is not None:
        import capo_imagebuilder.types.workflow

        out["workflow"] = capo_imagebuilder.types.workflow._deserialize_json(
            data["workflow"]
        )
    if data.get("latestVersionReferences") is not None:
        import capo_imagebuilder.types.latest_version_references

        out["latest_version_references"] = (
            capo_imagebuilder.types.latest_version_references._deserialize_json(
                data["latestVersionReferences"]
            )
        )
    return out
