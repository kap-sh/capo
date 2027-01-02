"""Generated from Smithy shape ``com.amazonaws.applicationinsights#DescribeWorkloadResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.remarks
    import capo_application_insights.types.workload_configuration
    import capo_application_insights.types.workload_id


class DescribeWorkloadResponse(TypedDict, closed=True):
    workload_id: NotRequired["capo_application_insights.types.workload_id.WorkloadId"]
    """<p>The ID of the workload.</p>"""
    workload_remarks: NotRequired["capo_application_insights.types.remarks.Remarks"]
    """<p>If logging is supported for the resource type, shows whether the component has configured logs to be monitored.</p>"""
    workload_configuration: NotRequired[
        "capo_application_insights.types.workload_configuration.WorkloadConfiguration"
    ]
    """<p>The configuration settings of the workload. The value is the escaped JSON of the configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeWorkloadResponse:
    out: DescribeWorkloadResponse = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("WorkloadRemarks") is not None:
        out["workload_remarks"] = data["WorkloadRemarks"]
    if data.get("WorkloadConfiguration") is not None:
        import capo_application_insights.types.workload_configuration

        out["workload_configuration"] = (
            capo_application_insights.types.workload_configuration._deserialize_aws_json_1_1(
                data["WorkloadConfiguration"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeWorkloadResponse:
    out: DescribeWorkloadResponse = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("WorkloadRemarks") is not None:
        out["workload_remarks"] = data["WorkloadRemarks"]
    if data.get("WorkloadConfiguration") is not None:
        import capo_application_insights.types.workload_configuration

        out["workload_configuration"] = (
            capo_application_insights.types.workload_configuration._deserialize_cbor(
                data["WorkloadConfiguration"]
            )
        )
    return out
