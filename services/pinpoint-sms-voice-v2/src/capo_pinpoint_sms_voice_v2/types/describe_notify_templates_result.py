"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeNotifyTemplatesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.notify_template_information_list


class DescribeNotifyTemplatesResult(TypedDict, closed=True):
    notify_templates: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.notify_template_information_list.NotifyTemplateInformationList"
    ]
    """<p>An array of NotifyTemplateInformation objects that contain the results.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. If this field is empty then there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeNotifyTemplatesResult:
    out: DescribeNotifyTemplatesResult = {}  # type: ignore[typeddict-item]
    if data.get("NotifyTemplates") is not None:
        import capo_pinpoint_sms_voice_v2.types.notify_template_information_list

        out["notify_templates"] = (
            capo_pinpoint_sms_voice_v2.types.notify_template_information_list._deserialize_aws_json_1_0(
                data["NotifyTemplates"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
