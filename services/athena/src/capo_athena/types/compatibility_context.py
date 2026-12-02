"""Generated from Smithy shape ``com.amazonaws.athena#CompatibilityContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.compatibility_id
    import capo_athena.types.query_execution_id
    import capo_athena.types.work_group_name


class CompatibilityContext(TypedDict, closed=True):
    id: NotRequired["capo_athena.types.compatibility_id.CompatibilityId"]
    """<p>The unique ID of the translation.</p>"""
    source_query_execution_id: NotRequired[
        "capo_athena.types.query_execution_id.QueryExecutionId"
    ]
    """<p>The ID of the original query execution that was translated.</p>"""
    source_work_group: NotRequired["capo_athena.types.work_group_name.WorkGroupName"]
    """<p>The name of the workgroup that ran the original query.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CompatibilityContext) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "source_query_execution_id" in value:
        out["SourceQueryExecutionId"] = value["source_query_execution_id"]
    if "source_work_group" in value:
        out["SourceWorkGroup"] = value["source_work_group"]
    return out


def deserialize_json(data: dict) -> CompatibilityContext:
    out: CompatibilityContext = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("SourceQueryExecutionId") is not None:
        out["source_query_execution_id"] = data["SourceQueryExecutionId"]
    if data.get("SourceWorkGroup") is not None:
        out["source_work_group"] = data["SourceWorkGroup"]
    return out
