"""Generated from Smithy shape ``com.amazonaws.lightsail#SetupHistory``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.non_empty_string
    import capo_lightsail.types.setup_execution_details_list
    import capo_lightsail.types.setup_history_resource
    import capo_lightsail.types.setup_request
    import capo_lightsail.types.setup_status


class SetupHistory(TypedDict, closed=True):
    operation_id: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>A GUID that's used to identify the operation.</p>"""
    request: NotRequired["capo_lightsail.types.setup_request.SetupRequest"]
    """<p>Information about the specified request.</p>"""
    resource: NotRequired[
        "capo_lightsail.types.setup_history_resource.SetupHistoryResource"
    ]
    """<p>The target resource name for the request.</p>"""
    execution_details: NotRequired[
        "capo_lightsail.types.setup_execution_details_list.SetupExecutionDetailsList"
    ]
    """<p>Describes the full details of the request.</p>"""
    status: NotRequired["capo_lightsail.types.setup_status.SetupStatus"]
    """<p>The status of the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SetupHistory:
    out: SetupHistory = {}  # type: ignore[typeddict-item]
    if data.get("operationId") is not None:
        out["operation_id"] = data["operationId"]
    if data.get("request") is not None:
        import capo_lightsail.types.setup_request

        out["request"] = capo_lightsail.types.setup_request._deserialize_aws_json_1_1(
            data["request"]
        )
    if data.get("resource") is not None:
        import capo_lightsail.types.setup_history_resource

        out["resource"] = (
            capo_lightsail.types.setup_history_resource._deserialize_aws_json_1_1(
                data["resource"]
            )
        )
    if data.get("executionDetails") is not None:
        import capo_lightsail.types.setup_execution_details_list

        out["execution_details"] = (
            capo_lightsail.types.setup_execution_details_list._deserialize_aws_json_1_1(
                data["executionDetails"]
            )
        )
    if data.get("status") is not None:
        import capo_lightsail.types.setup_status

        out["status"] = capo_lightsail.types.setup_status._deserialize_aws_json_1_1(
            data["status"]
        )
    return out
