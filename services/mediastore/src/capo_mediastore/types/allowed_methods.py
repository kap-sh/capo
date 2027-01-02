"""Generated from Smithy shape ``com.amazonaws.mediastore#AllowedMethods``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediastore.types.method_name

AllowedMethods: TypeAlias = list["capo_mediastore.types.method_name.MethodName"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AllowedMethods) -> list:
    import capo_mediastore.types.method_name

    out: list = []
    for item in value:
        out.append(capo_mediastore.types.method_name._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> AllowedMethods:
    import capo_mediastore.types.method_name

    out: AllowedMethods = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediastore.types.method_name._deserialize_aws_json_1_1(item))
    return out
