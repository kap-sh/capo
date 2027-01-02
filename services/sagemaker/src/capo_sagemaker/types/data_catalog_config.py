"""Generated from Smithy shape ``com.amazonaws.sagemaker#DataCatalogConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.catalog
    import capo_sagemaker.types.database
    import capo_sagemaker.types.table_name


class DataCatalogConfig(TypedDict, closed=True):
    table_name: NotRequired["capo_sagemaker.types.table_name.TableName"]
    """<p>The name of the Glue table.</p>"""
    catalog: NotRequired["capo_sagemaker.types.catalog.Catalog"]
    """<p>The name of the Glue table catalog.</p>"""
    database: NotRequired["capo_sagemaker.types.database.Database"]
    """<p>The name of the Glue table database.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataCatalogConfig) -> dict:
    out: dict = {}
    if "table_name" in value:
        out["TableName"] = value["table_name"]
    if "catalog" in value:
        out["Catalog"] = value["catalog"]
    if "database" in value:
        out["Database"] = value["database"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> DataCatalogConfig:
    out: DataCatalogConfig = {}  # type: ignore[typeddict-item]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    if data.get("Database") is not None:
        out["database"] = data["Database"]
    return out
