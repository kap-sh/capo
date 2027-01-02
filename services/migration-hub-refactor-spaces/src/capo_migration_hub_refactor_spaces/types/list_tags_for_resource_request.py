"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.string


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_migration_hub_refactor_spaces.types.string.String"
    """<p>The Amazon Resource Name (ARN) of the resource. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
