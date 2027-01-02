"""Generated from Smithy shape ``com.amazonaws.lightsail#Sessions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.session

Sessions: TypeAlias = list["capo_lightsail.types.session.Session"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Sessions:
    import capo_lightsail.types.session

    out: Sessions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.session._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: Sessions) -> list[Any]:
    import capo_lightsail.types.session

    return [capo_lightsail.types.session._redact_sensitive(item) for item in value]
