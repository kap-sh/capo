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
def _serialize_json(value: UpdateCampaignOutboundCallConfigRequest) -> dict:
    out: dict = {}
    if "connect_contact_flow_id" in value:
        out["connectContactFlowId"] = value["connect_contact_flow_id"]
    if "connect_source_phone_number" in value:
        out["connectSourcePhoneNumber"] = value["connect_source_phone_number"]
    if "answer_machine_detection_config" in value:
        import capo_connectcampaigns.types.answer_machine_detection_config

        out["answerMachineDetectionConfig"] = (
            capo_connectcampaigns.types.answer_machine_detection_config._serialize_json(
                value["answer_machine_detection_config"]
            )
        )
    return out
