"""Generated from Smithy shape ``com.amazonaws.appflow#MetadataCatalogConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.glue_data_catalog_config


class MetadataCatalogConfig(TypedDict, closed=True):
    glue_data_catalog: NotRequired[
        "capo_appflow.types.glue_data_catalog_config.GlueDataCatalogConfig"
    ]
    """<p>Specifies the configuration that Amazon AppFlow uses when it catalogs your data with the Glue Data Catalog.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MetadataCatalogConfig) -> dict:
    out: dict = {}
    if "glue_data_catalog" in value:
        import capo_appflow.types.glue_data_catalog_config

        out["glueDataCatalog"] = (
            capo_appflow.types.glue_data_catalog_config._serialize_json(
                value["glue_data_catalog"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MetadataCatalogConfig:
    out: MetadataCatalogConfig = {}  # type: ignore[typeddict-item]
    if data.get("glueDataCatalog") is not None:
        import capo_appflow.types.glue_data_catalog_config

        out["glue_data_catalog"] = (
            capo_appflow.types.glue_data_catalog_config._deserialize_json(
                data["glueDataCatalog"]
            )
        )
    return out
