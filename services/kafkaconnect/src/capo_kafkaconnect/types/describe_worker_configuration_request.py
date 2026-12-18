"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#DescribeWorkerConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string


class DescribeWorkerConfigurationRequest(TypedDict, closed=True):
    worker_configuration_arn: "capo_kafkaconnect.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the worker configuration that you want to get information about.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeWorkerConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeWorkerConfigurationRequest:
    out: DescribeWorkerConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("workerConfigurationArn") is not None:
        out["worker_configuration_arn"] = data["workerConfigurationArn"]
    else:
        out["worker_configuration_arn"] = ""
    return out
