"""Generated from Smithy shape ``com.amazonaws.pinpoint#TreatmentResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__integer
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.campaign_state
    import capo_pinpoint.types.custom_delivery_configuration
    import capo_pinpoint.types.message_configuration
    import capo_pinpoint.types.schedule
    import capo_pinpoint.types.template_configuration


class TreatmentResource(TypedDict, closed=True):
    custom_delivery_configuration: NotRequired[
        "capo_pinpoint.types.custom_delivery_configuration.CustomDeliveryConfiguration"
    ]
    """<p>The delivery configuration settings for sending the treatment through a custom channel. This object is required if the MessageConfiguration object for the treatment specifies a CustomMessage object.</p>"""
    id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the treatment.</p>"""
    message_configuration: NotRequired[
        "capo_pinpoint.types.message_configuration.MessageConfiguration"
    ]
    """<p>The message configuration settings for the treatment.</p>"""
    schedule: NotRequired["capo_pinpoint.types.schedule.Schedule"]
    """<p>The schedule settings for the treatment.</p>"""
    size_percent: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The allocated percentage of users (segment members) that the treatment is sent to.</p>"""
    state: NotRequired["capo_pinpoint.types.campaign_state.CampaignState"]
    """<p>The current status of the treatment.</p>"""
    template_configuration: NotRequired[
        "capo_pinpoint.types.template_configuration.TemplateConfiguration"
    ]
    """<p>The message template to use for the treatment.</p>"""
    treatment_description: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The custom description of the treatment.</p>"""
    treatment_name: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The custom name of the treatment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TreatmentResource:
    out: TreatmentResource = {}  # type: ignore[typeddict-item]
    if data.get("CustomDeliveryConfiguration") is not None:
        import capo_pinpoint.types.custom_delivery_configuration

        out["custom_delivery_configuration"] = (
            capo_pinpoint.types.custom_delivery_configuration._deserialize_json(
                data["CustomDeliveryConfiguration"]
            )
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("MessageConfiguration") is not None:
        import capo_pinpoint.types.message_configuration

        out["message_configuration"] = (
            capo_pinpoint.types.message_configuration._deserialize_json(
                data["MessageConfiguration"]
            )
        )
    if data.get("Schedule") is not None:
        import capo_pinpoint.types.schedule

        out["schedule"] = capo_pinpoint.types.schedule._deserialize_json(
            data["Schedule"]
        )
    if data.get("SizePercent") is not None:
        out["size_percent"] = data["SizePercent"]
    if data.get("State") is not None:
        import capo_pinpoint.types.campaign_state

        out["state"] = capo_pinpoint.types.campaign_state._deserialize_json(
            data["State"]
        )
    if data.get("TemplateConfiguration") is not None:
        import capo_pinpoint.types.template_configuration

        out["template_configuration"] = (
            capo_pinpoint.types.template_configuration._deserialize_json(
                data["TemplateConfiguration"]
            )
        )
    if data.get("TreatmentDescription") is not None:
        out["treatment_description"] = data["TreatmentDescription"]
    if data.get("TreatmentName") is not None:
        out["treatment_name"] = data["TreatmentName"]
    return out
