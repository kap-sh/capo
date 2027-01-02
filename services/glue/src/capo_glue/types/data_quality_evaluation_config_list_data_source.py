"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityEvaluationConfigListDataSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_evaluation_config_list_glue_tables


class DataQualityEvaluationConfigListDataSource(TypedDict, closed=True):
    glue_tables: NotRequired[
        "capo_glue.types.data_quality_evaluation_config_list_glue_tables.DataQualityEvaluationConfigListGlueTables"
    ]
    """<p>The Glue Data Catalog tables that the configuration applies to.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DataQualityEvaluationConfigListDataSource:
    out: DataQualityEvaluationConfigListDataSource = {}  # type: ignore[typeddict-item]
    if data.get("GlueTables") is not None:
        import capo_glue.types.data_quality_evaluation_config_list_glue_tables

        out["glue_tables"] = (
            capo_glue.types.data_quality_evaluation_config_list_glue_tables._deserialize_aws_json_1_1(
                data["GlueTables"]
            )
        )
    return out
