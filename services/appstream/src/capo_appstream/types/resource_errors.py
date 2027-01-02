"""Generated from Smithy shape ``com.amazonaws.appstream#ResourceErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.resource_error

ResourceErrors: TypeAlias = list["capo_appstream.types.resource_error.ResourceError"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceErrors:
    import capo_appstream.types.resource_error

    out: ResourceErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.resource_error._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ResourceErrors:
    import capo_appstream.types.resource_error

    out: ResourceErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.resource_error._deserialize_cbor(item))
    return out
