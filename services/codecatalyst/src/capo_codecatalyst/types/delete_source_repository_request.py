"""Generated from Smithy shape ``com.amazonaws.codecatalyst#DeleteSourceRepositoryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.name_string
    import capo_codecatalyst.types.source_repository_name_string


class DeleteSourceRepositoryRequest(TypedDict, closed=True):
    space_name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the space.</p>"""
    project_name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the project in the space.</p>"""
    name: "capo_codecatalyst.types.source_repository_name_string.SourceRepositoryNameString"
    """<p>The name of the source repository.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSourceRepositoryRequest) -> dict:
    out: dict = {}
    return out
