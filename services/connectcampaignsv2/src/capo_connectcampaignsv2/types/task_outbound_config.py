"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#TaskOutboundConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.contact_flow_id
    import capo_connectcampaignsv2.types.task_template_id


class TaskOutboundConfig(TypedDict, closed=True):
    contact_flow_id: NotRequired[
        "capo_connectcampaignsv2.types.contact_flow_id.ContactFlowId"
    ]
    task_template_id: NotRequired[
        "capo_connectcampaignsv2.types.task_template_id.TaskTemplateId"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskOutboundConfig) -> dict:
    out: dict = {}
    if "contact_flow_id" in value:
        out["contactFlowId"] = value["contact_flow_id"]
    if "task_template_id" in value:
        out["taskTemplateId"] = value["task_template_id"]
    return out


def _deserialize_json(data: dict) -> TaskOutboundConfig:
    out: TaskOutboundConfig = {}  # type: ignore[typeddict-item]
    if data.get("contactFlowId") is not None:
        out["contact_flow_id"] = data["contactFlowId"]
    if data.get("taskTemplateId") is not None:
        out["task_template_id"] = data["taskTemplateId"]
    return out
