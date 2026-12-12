"""Generated from Smithy shape ``com.amazon.awshealthlakedatatransformationfrontendservice#TransformDataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_healthlake.types.transform_data_warning_list


class TransformDataResponse(TypedDict, closed=True):
    transformed_data: "str"
    """<p>The transformed FHIR R4 JSON output.</p>"""
    drift_report: NotRequired["str"]
    """<p>The drift report comparing transformation output against ground truth. HealthLake populates this field only when you enable drift detection and ground truth is available.</p>"""
    warnings: NotRequired[
        "capo_healthlake.types.transform_data_warning_list.TransformDataWarningList"
    ]
    """Non-fatal conversion warnings, grouped. Set on every successful CSV conversion, whatever DriftDetectionEnabled says, and empty when there are none. Unset for other input formats. Rows the converter skipped are reported here too, as groups with Severity ROW_SKIPPED_CUSTOMER or ROW_SKIPPED_SERVER; the call still succeeds. A conversion that fails as a whole returns ValidationException and no Warnings. Each entry is one group: the row warnings that share a table, column and reason code, with Count saying how many there are. Each table-level warning (one not about a row) is an entry of its own. For CHILD_TABLE_NOT_FOUND, TableName is the missing child table; for JOIN_COLUMN_NOT_FOUND, ColumnName is the missing join column. Entries do not identify rows. Groups are in the order their first warning appears. The service returns at most 100 groups and at most 256 KB of warnings as it estimates their JSON size; see WarningCount and WarningsTruncated."""
    warning_count: NotRequired["int"]
    """Total number of warnings the conversion produced, before grouping and before any groups were left out."""
    warnings_truncated: NotRequired["bool"]
    """True when groups were left out of Warnings because of the group or size limit. Warnings can hold fewer entries than WarningCount without being truncated, since one entry stands for a whole group."""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: TransformDataResponse) -> dict:
    out: dict = {}
    out["TransformedData"] = value["transformed_data"]
    if "drift_report" in value:
        out["DriftReport"] = value["drift_report"]
    if "warnings" in value:
        import capo_healthlake.types.transform_data_warning_list

        out["Warnings"] = (
            capo_healthlake.types.transform_data_warning_list.serialize_aws_json_1_0(
                value["warnings"]
            )
        )
    if "warning_count" in value:
        out["WarningCount"] = value["warning_count"]
    if "warnings_truncated" in value:
        out["WarningsTruncated"] = value["warnings_truncated"]
    return out


def deserialize_aws_json_1_0(data: dict) -> TransformDataResponse:
    out: TransformDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("TransformedData") is not None:
        out["transformed_data"] = data["TransformedData"]
    else:
        out["transformed_data"] = ""
    if data.get("DriftReport") is not None:
        out["drift_report"] = data["DriftReport"]
    if data.get("Warnings") is not None:
        import capo_healthlake.types.transform_data_warning_list

        out["warnings"] = (
            capo_healthlake.types.transform_data_warning_list.deserialize_aws_json_1_0(
                data["Warnings"]
            )
        )
    if data.get("WarningCount") is not None:
        out["warning_count"] = data["WarningCount"]
    if data.get("WarningsTruncated") is not None:
        out["warnings_truncated"] = data["WarningsTruncated"]
    return out
