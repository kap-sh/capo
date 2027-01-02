"""Generated from Smithy shape ``com.amazonaws.quicksight#TablePathElement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.table_path_element_id
    import capo_quicksight.types.table_path_element_name


class TablePathElement(TypedDict, closed=True):
    name: NotRequired[
        "capo_quicksight.types.table_path_element_name.TablePathElementName"
    ]
    """<p>The name of the path element.</p>"""
    id: NotRequired["capo_quicksight.types.table_path_element_id.TablePathElementId"]
    """<p>The unique identifier of the path element.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TablePathElement) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "id" in value:
        out["Id"] = value["id"]
    return out


def _deserialize_json(data: dict) -> TablePathElement:
    out: TablePathElement = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
