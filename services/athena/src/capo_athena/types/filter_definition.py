"""Generated from Smithy shape ``com.amazonaws.athena#FilterDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.notebook_name


class FilterDefinition(TypedDict, closed=True):
    name: NotRequired["capo_athena.types.notebook_name.NotebookName"]
    """<p>The name of the notebook to search for.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: FilterDefinition) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


def deserialize_json(data: dict) -> FilterDefinition:
    out: FilterDefinition = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
