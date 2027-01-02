"""Generated from Smithy shape ``com.amazonaws.glue#CatalogTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.catalog_target

CatalogTargetList: TypeAlias = list["capo_glue.types.catalog_target.CatalogTarget"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CatalogTargetList) -> list:
    import capo_glue.types.catalog_target

    out: list = []
    for item in value:
        out.append(capo_glue.types.catalog_target._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> CatalogTargetList:
    import capo_glue.types.catalog_target

    out: CatalogTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.catalog_target._deserialize_aws_json_1_1(item))
    return out
