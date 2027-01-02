"""Generated from Smithy shape ``com.amazonaws.glue#CatalogList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.catalog

CatalogList: TypeAlias = list["capo_glue.types.catalog.Catalog"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CatalogList:
    import capo_glue.types.catalog

    out: CatalogList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.catalog._deserialize_aws_json_1_1(item))
    return out
