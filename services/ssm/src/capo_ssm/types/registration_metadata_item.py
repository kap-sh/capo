"""Generated from Smithy shape ``com.amazonaws.ssm#RegistrationMetadataItem``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.registration_metadata_key
    import capo_ssm.types.registration_metadata_value


class RegistrationMetadataItem(TypedDict, closed=True):
    key: "capo_ssm.types.registration_metadata_key.RegistrationMetadataKey"
    """<p>Reserved for internal use.</p>"""
    value: "capo_ssm.types.registration_metadata_value.RegistrationMetadataValue"
    """<p>Reserved for internal use.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RegistrationMetadataItem) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    out["Value"] = value["value"]
    return out
