"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#ConfigurationContent``."""

import base64
from typing import TypeAlias

"""The content of a deployed AWS AppConfig configuration."""
ConfigurationContent: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ConfigurationContent) -> str:
    return base64.b64encode(value).decode("ascii")


def deserialize_aws_json_1_1(data: str) -> ConfigurationContent:
    return base64.b64decode(data)
