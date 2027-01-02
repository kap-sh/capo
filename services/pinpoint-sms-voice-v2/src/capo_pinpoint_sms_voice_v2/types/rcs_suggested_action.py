"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RcsSuggestedAction``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_pinpoint_sms_voice_v2.errors import SerializationError
from capo_pinpoint_sms_voice_v2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.rcs_create_calendar_event_action
    import capo_pinpoint_sms_voice_v2.types.rcs_dial_phone_action
    import capo_pinpoint_sms_voice_v2.types.rcs_open_url_action
    import capo_pinpoint_sms_voice_v2.types.rcs_reply_action
    import capo_pinpoint_sms_voice_v2.types.rcs_request_location_action
    import capo_pinpoint_sms_voice_v2.types.rcs_show_location_action


class RcsSuggestedActionReplyMember(TypedDict, closed=True):
    Reply: "capo_pinpoint_sms_voice_v2.types.rcs_reply_action.RcsReplyAction"


class RcsSuggestedActionOpenUrlMember(TypedDict, closed=True):
    OpenUrl: "capo_pinpoint_sms_voice_v2.types.rcs_open_url_action.RcsOpenUrlAction"


class RcsSuggestedActionDialPhoneMember(TypedDict, closed=True):
    DialPhone: (
        "capo_pinpoint_sms_voice_v2.types.rcs_dial_phone_action.RcsDialPhoneAction"
    )


class RcsSuggestedActionShowLocationMember(TypedDict, closed=True):
    ShowLocation: "capo_pinpoint_sms_voice_v2.types.rcs_show_location_action.RcsShowLocationAction"


class RcsSuggestedActionRequestLocationMember(TypedDict, closed=True):
    RequestLocation: "capo_pinpoint_sms_voice_v2.types.rcs_request_location_action.RcsRequestLocationAction"


class RcsSuggestedActionCreateCalendarEventMember(TypedDict, closed=True):
    CreateCalendarEvent: "capo_pinpoint_sms_voice_v2.types.rcs_create_calendar_event_action.RcsCreateCalendarEventAction"


RcsSuggestedAction: TypeAlias = (
    RcsSuggestedActionReplyMember
    | RcsSuggestedActionOpenUrlMember
    | RcsSuggestedActionDialPhoneMember
    | RcsSuggestedActionShowLocationMember
    | RcsSuggestedActionRequestLocationMember
    | RcsSuggestedActionCreateCalendarEventMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RcsSuggestedAction) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RcsSuggestedAction: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Reply" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_reply_action

        return {
            "Reply": capo_pinpoint_sms_voice_v2.types.rcs_reply_action._serialize_aws_json_1_0(
                value["Reply"]
            )
        }
    elif "OpenUrl" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_open_url_action

        return {
            "OpenUrl": capo_pinpoint_sms_voice_v2.types.rcs_open_url_action._serialize_aws_json_1_0(
                value["OpenUrl"]
            )
        }
    elif "DialPhone" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_dial_phone_action

        return {
            "DialPhone": capo_pinpoint_sms_voice_v2.types.rcs_dial_phone_action._serialize_aws_json_1_0(
                value["DialPhone"]
            )
        }
    elif "ShowLocation" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_show_location_action

        return {
            "ShowLocation": capo_pinpoint_sms_voice_v2.types.rcs_show_location_action._serialize_aws_json_1_0(
                value["ShowLocation"]
            )
        }
    elif "RequestLocation" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_request_location_action

        return {
            "RequestLocation": capo_pinpoint_sms_voice_v2.types.rcs_request_location_action._serialize_aws_json_1_0(
                value["RequestLocation"]
            )
        }
    elif "CreateCalendarEvent" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_create_calendar_event_action

        return {
            "CreateCalendarEvent": capo_pinpoint_sms_voice_v2.types.rcs_create_calendar_event_action._serialize_aws_json_1_0(
                value["CreateCalendarEvent"]
            )
        }
    else:
        raise SerializationError("RcsSuggestedAction: no variant present")
