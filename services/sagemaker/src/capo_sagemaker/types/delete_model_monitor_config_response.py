"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeleteModelMonitorConfigResponse``."""

from typing_extensions import TypedDict


class DeleteModelMonitorConfigResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteModelMonitorConfigResponse) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteModelMonitorConfigResponse:
    out: DeleteModelMonitorConfigResponse = {}  # type: ignore[typeddict-item]
    return out
