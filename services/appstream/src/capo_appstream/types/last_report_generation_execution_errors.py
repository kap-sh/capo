"""Generated from Smithy shape ``com.amazonaws.appstream#LastReportGenerationExecutionErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.last_report_generation_execution_error

LastReportGenerationExecutionErrors: TypeAlias = list[
    "capo_appstream.types.last_report_generation_execution_error.LastReportGenerationExecutionError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LastReportGenerationExecutionErrors:
    import capo_appstream.types.last_report_generation_execution_error

    out: LastReportGenerationExecutionErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appstream.types.last_report_generation_execution_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LastReportGenerationExecutionErrors:
    import capo_appstream.types.last_report_generation_execution_error

    out: LastReportGenerationExecutionErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appstream.types.last_report_generation_execution_error._deserialize_cbor(
                item
            )
        )
    return out
