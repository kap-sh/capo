"""Generated from Smithy shape ``com.amazonaws.supplychain#DataIntegrationFlowExecutionOutputMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_supplychain.types.data_integration_flow_execution_diagnostic_reports_root_s3_uri


class DataIntegrationFlowExecutionOutputMetadata(TypedDict, closed=True):
    diagnostic_reports_root_s3_uri: NotRequired[
        "capo_supplychain.types.data_integration_flow_execution_diagnostic_reports_root_s3_uri.DataIntegrationFlowExecutionDiagnosticReportsRootS3URI"
    ]
    """<p>The S3 URI under which all diagnostic files (such as deduped records if any) are stored.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataIntegrationFlowExecutionOutputMetadata:
    out: DataIntegrationFlowExecutionOutputMetadata = {}  # type: ignore[typeddict-item]
    if data.get("diagnosticReportsRootS3URI") is not None:
        out["diagnostic_reports_root_s3_uri"] = data["diagnosticReportsRootS3URI"]
    return out
