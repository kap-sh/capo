"""Generated from Smithy shape ``com.amazonaws.connect#UpdateUserPhoneConfigRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.user_id
    import capo_connect.types.user_phone_config


class UpdateUserPhoneConfigRequest(TypedDict, closed=True):
    phone_config: "capo_connect.types.user_phone_config.UserPhoneConfig"
    """<p>Information about phone configuration settings for the user.</p>"""
    user_id: "capo_connect.types.user_id.UserId"
    """<p>The identifier of the user account.</p>"""
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateUserPhoneConfigRequest) -> dict:
    out: dict = {}
    import capo_connect.types.user_phone_config

    out["PhoneConfig"] = capo_connect.types.user_phone_config._serialize_json(
        value["phone_config"]
    )
    return out


def _redact_sensitive(value: UpdateUserPhoneConfigRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "phone_config" in value:
        import capo_connect.types.user_phone_config

        out["phone_config"] = capo_connect.types.user_phone_config._redact_sensitive(
            value["phone_config"]
        )
    return out
