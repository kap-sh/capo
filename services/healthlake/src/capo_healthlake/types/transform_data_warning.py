"""Generated from Smithy shape ``com.amazon.awshealthlakedatatransformationfrontendservice#TransformDataWarning``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_healthlake.types.transform_data_warning_code
    import capo_healthlake.types.transform_data_warning_message
    import capo_healthlake.types.transform_data_warning_name


class TransformDataWarning(TypedDict, closed=True):
    table_name: NotRequired[
        "capo_healthlake.types.transform_data_warning_name.TransformDataWarningName"
    ]
    """Source table (CSV file) the warnings are about."""
    column_name: NotRequired[
        "capo_healthlake.types.transform_data_warning_name.TransformDataWarningName"
    ]
    """Source column the warnings are about, when they concern one column."""
    reason_code: (
        "capo_healthlake.types.transform_data_warning_code.TransformDataWarningCode"
    )
    """Machine-readable reason, for example VALUE_NOT_IN_VALUE_MAP or DATE_PARSE_FAILED, or UNSPECIFIED when the converter gave no code. Open set: new codes can appear without a model change."""
    kind: NotRequired[
        "capo_healthlake.types.transform_data_warning_code.TransformDataWarningCode"
    ]
    """Effect on the output: ROW_SKIPPED, RESOURCE_SKIPPED, RESOURCE_REPLACED, VALUE_DROPPED, FIELD_OMITTED, VALUE_DEGRADED or CONFIG_NOTE. Open set."""
    severity: (
        "capo_healthlake.types.transform_data_warning_code.TransformDataWarningCode"
    )
    """ROW_SKIPPED_CUSTOMER, ROW_SKIPPED_SERVER or INFO. Open set. ROW_SKIPPED_CUSTOMER and ROW_SKIPPED_SERVER mean the rows in this group were not converted; ROW_SKIPPED_SERVER may succeed on retry."""
    message: "capo_healthlake.types.transform_data_warning_message.TransformDataWarningMessage"
    """Fixed, value-free description of ReasonCode. It is the same text for every group with that code and never quotes a source value or a row's own message."""
    count: "int"
    """Number of warnings in this group, at least 1."""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: TransformDataWarning) -> dict:
    out: dict = {}
    if "table_name" in value:
        out["TableName"] = value["table_name"]
    if "column_name" in value:
        out["ColumnName"] = value["column_name"]
    out["ReasonCode"] = value["reason_code"]
    if "kind" in value:
        out["Kind"] = value["kind"]
    out["Severity"] = value["severity"]
    out["Message"] = value["message"]
    out["Count"] = value["count"]
    return out


def deserialize_aws_json_1_0(data: dict) -> TransformDataWarning:
    out: TransformDataWarning = {}  # type: ignore[typeddict-item]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("ColumnName") is not None:
        out["column_name"] = data["ColumnName"]
    if data.get("ReasonCode") is not None:
        out["reason_code"] = data["ReasonCode"]
    else:
        out["reason_code"] = ""
    if data.get("Kind") is not None:
        out["kind"] = data["Kind"]
    if data.get("Severity") is not None:
        out["severity"] = data["Severity"]
    else:
        out["severity"] = ""
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    else:
        out["count"] = 0
    return out
