"""Generated from Smithy shape ``com.amazonaws.datazone#AmazonQPropertiesInput``."""

from typing_extensions import NotRequired, TypedDict


class AmazonQPropertiesInput(TypedDict, closed=True):
    is_enabled: "bool"
    """<p>Specifies whether Amazon Q is enabled for the connection.</p>"""
    profile_arn: NotRequired["str"]
    """<p>The profile ARN of the connection's Amazon Q properties.</p>"""
    auth_mode: NotRequired["str"]
    """<p>The authentication mode of the connection's Amazon Q properties.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AmazonQPropertiesInput) -> dict:
    out: dict = {}
    out["isEnabled"] = value["is_enabled"]
    if "profile_arn" in value:
        out["profileArn"] = value["profile_arn"]
    if "auth_mode" in value:
        out["authMode"] = value["auth_mode"]
    return out
