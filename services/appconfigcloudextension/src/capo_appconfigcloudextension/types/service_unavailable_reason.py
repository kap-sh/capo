"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#ServiceUnavailableReason``."""

from typing import Literal, TypeAlias, cast

"""The reasons AWS Cloud Extensions can't serve a request now."""
ServiceUnavailableReason: TypeAlias = Literal[
    "PROFILE_LOADING",
    "EXTENSION_LOADING",
    "EXTENSION_REMOVED",
    "EXTENSION_RELOADED",
    "EXTENSION_EXITED",
    "RUNTIME_SHUTTING_DOWN",
    "SECRET_KEY_UNAVAILABLE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ServiceUnavailableReason) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> ServiceUnavailableReason:
    return cast(ServiceUnavailableReason, data)
