"""Generated from Smithy shape ``com.amazonaws.directoryservice#SchemaExtensionsInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.schema_extension_info

SchemaExtensionsInfo: TypeAlias = list[
    "capo_directory_service.types.schema_extension_info.SchemaExtensionInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SchemaExtensionsInfo:
    import capo_directory_service.types.schema_extension_info

    out: SchemaExtensionsInfo = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.schema_extension_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SchemaExtensionsInfo:
    import capo_directory_service.types.schema_extension_info

    out: SchemaExtensionsInfo = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.schema_extension_info._deserialize_cbor(item)
        )
    return out
