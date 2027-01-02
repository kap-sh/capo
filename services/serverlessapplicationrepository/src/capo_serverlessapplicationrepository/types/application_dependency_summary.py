"""Generated from Smithy shape ``com.amazonaws.serverlessapplicationrepository#ApplicationDependencySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_serverlessapplicationrepository.types.__string


class ApplicationDependencySummary(TypedDict, closed=True):
    application_id: NotRequired[
        "capo_serverlessapplicationrepository.types.__string.__string"
    ]
    """<p>The Amazon Resource Name (ARN) of the nested application.</p>"""
    semantic_version: NotRequired[
        "capo_serverlessapplicationrepository.types.__string.__string"
    ]
    """<p>The semantic version of the nested application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApplicationDependencySummary:
    out: ApplicationDependencySummary = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    if data.get("semanticVersion") is not None:
        out["semantic_version"] = data["semanticVersion"]
    return out
