"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#UpdateCampaignOutboundCallConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaigns.types.answer_machine_detection_config
    import capo_connectcampaigns.types.campaign_id
    import capo_connectcampaigns.types.contact_flow_id
    import capo_connectcampaigns.types.source_phone_number


class UpdateCampaignOutboundCallConfigRequest(TypedDict, closed=True):
    id: "capo_connectcampaigns.types.campaign_id.CampaignId"
    connect_contact_flow_id: NotRequired[
        "capo_connectcampaigns.types.contact_flow_id.ContactFlowId"
    ]
    connect_source_phone_number: NotRequired[
        "capo_connectcampaigns.types.source_phone_number.SourcePhoneNumber"
    ]
    answer_machine_detection_config: NotRequired[
        "capo_connectcampaigns.types.answer_machine_detection_config.AnswerMachineDetectionConfig"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: UpdateCampaignOutboundCallConfigRequest) -> dict:
    out: dict = {}
    if "connect_contact_flow_id" in value:
        out["connectContactFlowId"] = value["connect_contact_flow_id"]
    if "connect_source_phone_number" in value:
        out["connectSourcePhoneNumber"] = value["connect_source_phone_number"]
    if "answer_machine_detection_config" in value:
        import capo_connectcampaigns.types.answer_machine_detection_config

        out["answerMachineDetectionConfig"] = (
            capo_connectcampaigns.types.answer_machine_detection_config.serialize_json(
                value["answer_machine_detection_config"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateCampaignOutboundCallConfigRequest:
    out: UpdateCampaignOutboundCallConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("connectContactFlowId") is not None:
        out["connect_contact_flow_id"] = data["connectContactFlowId"]
    if data.get("connectSourcePhoneNumber") is not None:
        out["connect_source_phone_number"] = data["connectSourcePhoneNumber"]
    if data.get("answerMachineDetectionConfig") is not None:
        import capo_connectcampaigns.types.answer_machine_detection_config

        out["answer_machine_detection_config"] = (
            capo_connectcampaigns.types.answer_machine_detection_config.deserialize_json(
                data["answerMachineDetectionConfig"]
            )
        )
    return out
