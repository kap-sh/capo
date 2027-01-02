"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#StartSuiteRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.amazon_resource_name
    import capo_iotdeviceadvisor.types.endpoint
    import capo_iotdeviceadvisor.types.timestamp
    import capo_iotdeviceadvisor.types.uuid


class StartSuiteRunResponse(TypedDict, closed=True):
    suite_run_id: NotRequired["capo_iotdeviceadvisor.types.uuid.UUID"]
    """<p>Suite Run ID of the started suite run.</p>"""
    suite_run_arn: NotRequired[
        "capo_iotdeviceadvisor.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>Amazon Resource Name (ARN) of the started suite run.</p>"""
    created_at: NotRequired["capo_iotdeviceadvisor.types.timestamp.Timestamp"]
    """<p>Starts a Device Advisor test suite run based on suite create time.</p>"""
    endpoint: NotRequired["capo_iotdeviceadvisor.types.endpoint.Endpoint"]
    """<p>The response of an Device Advisor test endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartSuiteRunResponse:
    out: StartSuiteRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("suiteRunId") is not None:
        out["suite_run_id"] = data["suiteRunId"]
    if data.get("suiteRunArn") is not None:
        out["suite_run_arn"] = data["suiteRunArn"]
    if data.get("createdAt") is not None:
        import capo_iotdeviceadvisor.types.timestamp

        out["created_at"] = capo_iotdeviceadvisor.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("endpoint") is not None:
        out["endpoint"] = data["endpoint"]
    return out
