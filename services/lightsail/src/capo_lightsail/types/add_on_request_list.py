"""Generated from Smithy shape ``com.amazonaws.lightsail#AddOnRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.add_on_request

AddOnRequestList: TypeAlias = list["capo_lightsail.types.add_on_request.AddOnRequest"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddOnRequestList) -> list:
    import capo_lightsail.types.add_on_request

    out: list = []
    for item in value:
        out.append(capo_lightsail.types.add_on_request._serialize_aws_json_1_1(item))
    return out
