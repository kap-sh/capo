"""Generated from Smithy shape ``com.amazonaws.assurance#ProjectSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.project_name


class ProjectSummary(TypedDict, closed=True):
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProjectSummary) -> dict:
    out: dict = {}
    out["project"] = value["project"]
    return out


def deserialize_cbor(data: dict) -> ProjectSummary:
    out: ProjectSummary = {}  # type: ignore[typeddict-item]
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    return out
