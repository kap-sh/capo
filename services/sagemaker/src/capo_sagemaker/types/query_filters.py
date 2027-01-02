"""Generated from Smithy shape ``com.amazonaws.sagemaker#QueryFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.query_lineage_types
    import capo_sagemaker.types.query_properties
    import capo_sagemaker.types.query_types
    import capo_sagemaker.types.timestamp


class QueryFilters(TypedDict, closed=True):
    types: NotRequired["capo_sagemaker.types.query_types.QueryTypes"]
    """<p>Filter the lineage entities connected to the <code>StartArn</code> by type. For example: <code>DataSet</code>, <code>Model</code>, <code>Endpoint</code>, or <code>ModelDeployment</code>.</p>"""
    lineage_types: NotRequired[
        "capo_sagemaker.types.query_lineage_types.QueryLineageTypes"
    ]
    """<p>Filter the lineage entities connected to the <code>StartArn</code>(s) by the type of the lineage entity.</p>"""
    created_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Filter the lineage entities connected to the <code>StartArn</code>(s) by created date.</p>"""
    created_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Filter the lineage entities connected to the <code>StartArn</code>(s) after the create date.</p>"""
    modified_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Filter the lineage entities connected to the <code>StartArn</code>(s) before the last modified date.</p>"""
    modified_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Filter the lineage entities connected to the <code>StartArn</code>(s) after the last modified date.</p>"""
    properties: NotRequired["capo_sagemaker.types.query_properties.QueryProperties"]
    """<p>Filter the lineage entities connected to the <code>StartArn</code>(s) by a set if property key value pairs. If multiple pairs are provided, an entity is included in the results if it matches any of the provided pairs.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: QueryFilters) -> dict:
    out: dict = {}
    if "types" in value:
        import capo_sagemaker.types.query_types

        out["Types"] = capo_sagemaker.types.query_types._serialize_aws_json_1_1(
            value["types"]
        )
    if "lineage_types" in value:
        import capo_sagemaker.types.query_lineage_types

        out["LineageTypes"] = (
            capo_sagemaker.types.query_lineage_types._serialize_aws_json_1_1(
                value["lineage_types"]
            )
        )
    if "created_before" in value:
        import capo_sagemaker.types.timestamp

        out["CreatedBefore"] = capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
            value["created_before"]
        )
    if "created_after" in value:
        import capo_sagemaker.types.timestamp

        out["CreatedAfter"] = capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
            value["created_after"]
        )
    if "modified_before" in value:
        import capo_sagemaker.types.timestamp

        out["ModifiedBefore"] = capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
            value["modified_before"]
        )
    if "modified_after" in value:
        import capo_sagemaker.types.timestamp

        out["ModifiedAfter"] = capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
            value["modified_after"]
        )
    if "properties" in value:
        import capo_sagemaker.types.query_properties

        out["Properties"] = (
            capo_sagemaker.types.query_properties._serialize_aws_json_1_1(
                value["properties"]
            )
        )
    return out
