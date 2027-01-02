"""Generated from Smithy shape ``com.amazonaws.emr#ListNotebookExecutionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.date
    import capo_emr.types.marker
    import capo_emr.types.notebook_execution_status
    import capo_emr.types.xml_string
    import capo_emr.types.xml_string_max_len256

ListNotebookExecutionsInput = TypedDict(
    "ListNotebookExecutionsInput",
    {
        "editor_id": NotRequired[
            "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
        ],
        "status": NotRequired[
            "capo_emr.types.notebook_execution_status.NotebookExecutionStatus"
        ],
        "from": NotRequired["capo_emr.types.date.Date"],
        "to": NotRequired["capo_emr.types.date.Date"],
        "marker": NotRequired["capo_emr.types.marker.Marker"],
        "execution_engine_id": NotRequired["capo_emr.types.xml_string.XmlString"],
    },
    closed=True,
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListNotebookExecutionsInput) -> dict:
    out: dict = {}
    if "editor_id" in value:
        out["EditorId"] = value["editor_id"]
    if "status" in value:
        import capo_emr.types.notebook_execution_status

        out["Status"] = (
            capo_emr.types.notebook_execution_status._serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "from" in value:
        import capo_emr.types.date

        out["From"] = capo_emr.types.date._serialize_aws_json_1_1(value["from"])
    if "to" in value:
        import capo_emr.types.date

        out["To"] = capo_emr.types.date._serialize_aws_json_1_1(value["to"])
    if "marker" in value:
        out["Marker"] = value["marker"]
    if "execution_engine_id" in value:
        out["ExecutionEngineId"] = value["execution_engine_id"]
    return out
