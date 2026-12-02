"""Generated from Smithy shape ``com.amazonaws.glue#GetSystemTableRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.system_table_type


class GetSystemTableRequest(TypedDict, closed=True):
    system_table_type: "capo_glue.types.system_table_type.SystemTableType"
    """<p>The type of the system table to retrieve. Valid values are <code>GLUE_JOB_RUNS</code> and <code>GLUE_SESSIONS</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetSystemTableRequest) -> dict:
    out: dict = {}
    out["SystemTableType"] = value["system_table_type"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetSystemTableRequest:
    out: GetSystemTableRequest = {}  # type: ignore[typeddict-item]
    if data.get("SystemTableType") is not None:
        out["system_table_type"] = data["SystemTableType"]
    else:
        out["system_table_type"] = ""
    return out
