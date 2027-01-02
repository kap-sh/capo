"""Generated from Smithy shape ``com.amazonaws.appstream#Applications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.application

Applications: TypeAlias = list["capo_appstream.types.application.Application"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Applications:
    import capo_appstream.types.application

    out: Applications = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.application._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Applications:
    import capo_appstream.types.application

    out: Applications = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.application._deserialize_cbor(item))
    return out
