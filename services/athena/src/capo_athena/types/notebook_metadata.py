"""Generated from Smithy shape ``com.amazonaws.athena#NotebookMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.date
    import capo_athena.types.notebook_id
    import capo_athena.types.notebook_name
    import capo_athena.types.notebook_type
    import capo_athena.types.work_group_name


class NotebookMetadata(TypedDict, closed=True):
    notebook_id: NotRequired["capo_athena.types.notebook_id.NotebookId"]
    """<p>The notebook ID.</p>"""
    name: NotRequired["capo_athena.types.notebook_name.NotebookName"]
    """<p>The name of the notebook.</p>"""
    work_group: NotRequired["capo_athena.types.work_group_name.WorkGroupName"]
    """<p>The name of the Spark enabled workgroup to which the notebook belongs.</p>"""
    creation_time: NotRequired["capo_athena.types.date.Date"]
    """<p>The time when the notebook was created.</p>"""
    type: NotRequired["capo_athena.types.notebook_type.NotebookType"]
    """<p>The type of notebook. Currently, the only valid type is <code>IPYNB</code>.</p>"""
    last_modified_time: NotRequired["capo_athena.types.date.Date"]
    """<p>The time when the notebook was last modified.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: NotebookMetadata) -> dict:
    out: dict = {}
    if "notebook_id" in value:
        out["NotebookId"] = value["notebook_id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "work_group" in value:
        out["WorkGroup"] = value["work_group"]
    if "creation_time" in value:
        import capo_athena.types.date

        out["CreationTime"] = capo_athena.types.date.serialize_json(
            value["creation_time"]
        )
    if "type" in value:
        import capo_athena.types.notebook_type

        out["Type"] = capo_athena.types.notebook_type.serialize_json(value["type"])
    if "last_modified_time" in value:
        import capo_athena.types.date

        out["LastModifiedTime"] = capo_athena.types.date.serialize_json(
            value["last_modified_time"]
        )
    return out


def deserialize_json(data: dict) -> NotebookMetadata:
    out: NotebookMetadata = {}  # type: ignore[typeddict-item]
    if data.get("NotebookId") is not None:
        out["notebook_id"] = data["NotebookId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("WorkGroup") is not None:
        out["work_group"] = data["WorkGroup"]
    if data.get("CreationTime") is not None:
        import capo_athena.types.date

        out["creation_time"] = capo_athena.types.date.deserialize_json(
            data["CreationTime"]
        )
    if data.get("Type") is not None:
        import capo_athena.types.notebook_type

        out["type"] = capo_athena.types.notebook_type.deserialize_json(data["Type"])
    if data.get("LastModifiedTime") is not None:
        import capo_athena.types.date

        out["last_modified_time"] = capo_athena.types.date.deserialize_json(
            data["LastModifiedTime"]
        )
    return out
