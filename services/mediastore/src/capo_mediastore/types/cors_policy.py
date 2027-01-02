"""Generated from Smithy shape ``com.amazonaws.mediastore#CorsPolicy``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediastore.types.cors_rule

CorsPolicy: TypeAlias = list["capo_mediastore.types.cors_rule.CorsRule"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CorsPolicy) -> list:
    import capo_mediastore.types.cors_rule

    out: list = []
    for item in value:
        out.append(capo_mediastore.types.cors_rule._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> CorsPolicy:
    import capo_mediastore.types.cors_rule

    out: CorsPolicy = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediastore.types.cors_rule._deserialize_aws_json_1_1(item))
    return out
