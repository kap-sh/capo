"""Generated from Smithy shape ``com.amazonaws.glue#ConnectionTypeVariantList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.connection_type_variant

ConnectionTypeVariantList: TypeAlias = list[
    "capo_glue.types.connection_type_variant.ConnectionTypeVariant"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConnectionTypeVariantList:
    import capo_glue.types.connection_type_variant

    out: ConnectionTypeVariantList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.connection_type_variant._deserialize_aws_json_1_1(item)
        )
    return out
