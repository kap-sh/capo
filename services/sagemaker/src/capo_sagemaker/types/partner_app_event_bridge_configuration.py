"""Generated from Smithy shape ``com.amazonaws.sagemaker#PartnerAppEventBridgeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.event_bus_name


class PartnerAppEventBridgeConfiguration(TypedDict, closed=True):
    event_bus_name: "capo_sagemaker.types.event_bus_name.EventBusName"
    """<p>The name of an event bus in the same Amazon Web Services account and Region as the SageMaker Partner AI App. Specify the name, not the ARN. SageMaker doesn't check that the event bus exists, so create the event bus and allow the app's execution role to call <code>events:PutEvents</code> on it before you specify it.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PartnerAppEventBridgeConfiguration) -> dict:
    out: dict = {}
    out["EventBusName"] = value["event_bus_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> PartnerAppEventBridgeConfiguration:
    out: PartnerAppEventBridgeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EventBusName") is not None:
        out["event_bus_name"] = data["EventBusName"]
    else:
        out["event_bus_name"] = ""
    return out
