"""Generated from Smithy shape ``com.amazonaws.emr#SystemTable``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.system_table_status
    import capo_emr.types.system_table_status_reason
    import capo_emr.types.system_table_type


class SystemTable(TypedDict, closed=True):
    table_type: NotRequired["capo_emr.types.system_table_type.SystemTableType"]
    """<p>The type of the system table.</p>"""
    status: NotRequired["capo_emr.types.system_table_status.SystemTableStatus"]
    """<p>The status of the system table for the platform.</p>"""
    status_reason: NotRequired[
        "capo_emr.types.system_table_status_reason.SystemTableStatusReason"
    ]
    """<p>Why the table is <code>FAILED</code>. Present only when <code>Status</code> is <code>FAILED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SystemTable:
    out: SystemTable = {}  # type: ignore[typeddict-item]
    if data.get("TableType") is not None:
        import capo_emr.types.system_table_type

        out["table_type"] = capo_emr.types.system_table_type._deserialize_aws_json_1_1(
            data["TableType"]
        )
    if data.get("Status") is not None:
        import capo_emr.types.system_table_status

        out["status"] = capo_emr.types.system_table_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    return out
