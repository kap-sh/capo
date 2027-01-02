"""Generated from Smithy shape ``com.amazonaws.servicecatalog#LaunchPaths``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.launch_path

LaunchPaths: TypeAlias = list["capo_service_catalog.types.launch_path.LaunchPath"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LaunchPaths:
    import capo_service_catalog.types.launch_path

    out: LaunchPaths = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.launch_path._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LaunchPaths:
    import capo_service_catalog.types.launch_path

    out: LaunchPaths = []
    for item in data:
        if item is None:
            continue
        out.append(capo_service_catalog.types.launch_path._deserialize_cbor(item))
    return out
