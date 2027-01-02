"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#WhatsAppChannelSubtypeParameters``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.arn
    import capo_connectcampaignsv2.types.attributes
    import capo_connectcampaignsv2.types.destination_phone_number


class WhatsAppChannelSubtypeParameters(TypedDict, closed=True):
    destination_phone_number: (
        "capo_connectcampaignsv2.types.destination_phone_number.DestinationPhoneNumber"
    )
    connect_source_phone_number_arn: NotRequired[
        "capo_connectcampaignsv2.types.arn.Arn"
    ]
    template_arn: NotRequired["capo_connectcampaignsv2.types.arn.Arn"]
    template_parameters: "capo_connectcampaignsv2.types.attributes.Attributes"


# --- restJson1 ser/de ---
def _serialize_json(value: WhatsAppChannelSubtypeParameters) -> dict:
    out: dict = {}
    out["destinationPhoneNumber"] = value["destination_phone_number"]
    if "connect_source_phone_number_arn" in value:
        out["connectSourcePhoneNumberArn"] = value["connect_source_phone_number_arn"]
    if "template_arn" in value:
        out["templateArn"] = value["template_arn"]
    import capo_connectcampaignsv2.types.attributes

    out["templateParameters"] = (
        capo_connectcampaignsv2.types.attributes._serialize_json(
            value["template_parameters"]
        )
    )
    return out


def _redact_sensitive(value: WhatsAppChannelSubtypeParameters) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "destination_phone_number" in value:
        out["destination_phone_number"] = "*** Sensitive Data Redacted ***"
    if "template_parameters" in value:
        out["template_parameters"] = "*** Sensitive Data Redacted ***"
    return out
