"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#Target``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.channel_target_info
    import capo_ssm_contacts.types.contact_target_info


class Target(TypedDict, closed=True):
    channel_target_info: NotRequired[
        "capo_ssm_contacts.types.channel_target_info.ChannelTargetInfo"
    ]
    """<p>Information about the contact channel that Incident Manager engages.</p>"""
    contact_target_info: NotRequired[
        "capo_ssm_contacts.types.contact_target_info.ContactTargetInfo"
    ]
    """<p>Information about the contact that Incident Manager engages.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Target) -> dict:
    out: dict = {}
    if "channel_target_info" in value:
        import capo_ssm_contacts.types.channel_target_info

        out["ChannelTargetInfo"] = (
            capo_ssm_contacts.types.channel_target_info._serialize_aws_json_1_1(
                value["channel_target_info"]
            )
        )
    if "contact_target_info" in value:
        import capo_ssm_contacts.types.contact_target_info

        out["ContactTargetInfo"] = (
            capo_ssm_contacts.types.contact_target_info._serialize_aws_json_1_1(
                value["contact_target_info"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> Target:
    out: Target = {}  # type: ignore[typeddict-item]
    if data.get("ChannelTargetInfo") is not None:
        import capo_ssm_contacts.types.channel_target_info

        out["channel_target_info"] = (
            capo_ssm_contacts.types.channel_target_info._deserialize_aws_json_1_1(
                data["ChannelTargetInfo"]
            )
        )
    if data.get("ContactTargetInfo") is not None:
        import capo_ssm_contacts.types.contact_target_info

        out["contact_target_info"] = (
            capo_ssm_contacts.types.contact_target_info._deserialize_aws_json_1_1(
                data["ContactTargetInfo"]
            )
        )
    return out
