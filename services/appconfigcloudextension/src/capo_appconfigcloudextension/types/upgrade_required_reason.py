"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#UpgradeRequiredReason``."""

from typing import Literal, TypeAlias, cast

"""The reasons an Extension needs a newer version of AWS Cloud Extensions."""
UpgradeRequiredReason: TypeAlias = Literal[
    "EXTENSION_REQUIRES_RUNTIME_UPGRADE",
    "AUTHENTICATION_REQUIRES_RUNTIME_UPGRADE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpgradeRequiredReason) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> UpgradeRequiredReason:
    return cast(UpgradeRequiredReason, data)
