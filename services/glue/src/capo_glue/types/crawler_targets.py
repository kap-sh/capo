"""Generated from Smithy shape ``com.amazonaws.glue#CrawlerTargets``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_target_list
    import capo_glue.types.delta_target_list
    import capo_glue.types.dynamo_db_target_list
    import capo_glue.types.hudi_target_list
    import capo_glue.types.iceberg_target_list
    import capo_glue.types.jdbc_target_list
    import capo_glue.types.lineage_target_list
    import capo_glue.types.mongo_db_target_list
    import capo_glue.types.s3_target_list


class CrawlerTargets(TypedDict, closed=True):
    s3_targets: NotRequired["capo_glue.types.s3_target_list.S3TargetList"]
    """<p>Specifies Amazon Simple Storage Service (Amazon S3) targets.</p>"""
    jdbc_targets: NotRequired["capo_glue.types.jdbc_target_list.JdbcTargetList"]
    """<p>Specifies JDBC targets.</p>"""
    mongo_db_targets: NotRequired[
        "capo_glue.types.mongo_db_target_list.MongoDBTargetList"
    ]
    """<p>Specifies Amazon DocumentDB or MongoDB targets.</p>"""
    dynamo_db_targets: NotRequired[
        "capo_glue.types.dynamo_db_target_list.DynamoDBTargetList"
    ]
    """<p>Specifies Amazon DynamoDB targets.</p>"""
    catalog_targets: NotRequired[
        "capo_glue.types.catalog_target_list.CatalogTargetList"
    ]
    """<p>Specifies Glue Data Catalog targets.</p>"""
    delta_targets: NotRequired["capo_glue.types.delta_target_list.DeltaTargetList"]
    """<p>Specifies Delta data store targets.</p>"""
    iceberg_targets: NotRequired[
        "capo_glue.types.iceberg_target_list.IcebergTargetList"
    ]
    """<p>Specifies Apache Iceberg data store targets.</p>"""
    hudi_targets: NotRequired["capo_glue.types.hudi_target_list.HudiTargetList"]
    """<p>Specifies Apache Hudi data store targets.</p>"""
    lineage_targets: NotRequired[
        "capo_glue.types.lineage_target_list.LineageTargetList"
    ]
    """<p>Specifies lineage targets.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CrawlerTargets) -> dict:
    out: dict = {}
    if "s3_targets" in value:
        import capo_glue.types.s3_target_list

        out["S3Targets"] = capo_glue.types.s3_target_list._serialize_aws_json_1_1(
            value["s3_targets"]
        )
    if "jdbc_targets" in value:
        import capo_glue.types.jdbc_target_list

        out["JdbcTargets"] = capo_glue.types.jdbc_target_list._serialize_aws_json_1_1(
            value["jdbc_targets"]
        )
    if "mongo_db_targets" in value:
        import capo_glue.types.mongo_db_target_list

        out["MongoDBTargets"] = (
            capo_glue.types.mongo_db_target_list._serialize_aws_json_1_1(
                value["mongo_db_targets"]
            )
        )
    if "dynamo_db_targets" in value:
        import capo_glue.types.dynamo_db_target_list

        out["DynamoDBTargets"] = (
            capo_glue.types.dynamo_db_target_list._serialize_aws_json_1_1(
                value["dynamo_db_targets"]
            )
        )
    if "catalog_targets" in value:
        import capo_glue.types.catalog_target_list

        out["CatalogTargets"] = (
            capo_glue.types.catalog_target_list._serialize_aws_json_1_1(
                value["catalog_targets"]
            )
        )
    if "delta_targets" in value:
        import capo_glue.types.delta_target_list

        out["DeltaTargets"] = capo_glue.types.delta_target_list._serialize_aws_json_1_1(
            value["delta_targets"]
        )
    if "iceberg_targets" in value:
        import capo_glue.types.iceberg_target_list

        out["IcebergTargets"] = (
            capo_glue.types.iceberg_target_list._serialize_aws_json_1_1(
                value["iceberg_targets"]
            )
        )
    if "hudi_targets" in value:
        import capo_glue.types.hudi_target_list

        out["HudiTargets"] = capo_glue.types.hudi_target_list._serialize_aws_json_1_1(
            value["hudi_targets"]
        )
    if "lineage_targets" in value:
        import capo_glue.types.lineage_target_list

        out["LineageTargets"] = (
            capo_glue.types.lineage_target_list._serialize_aws_json_1_1(
                value["lineage_targets"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> CrawlerTargets:
    out: CrawlerTargets = {}  # type: ignore[typeddict-item]
    if data.get("S3Targets") is not None:
        import capo_glue.types.s3_target_list

        out["s3_targets"] = capo_glue.types.s3_target_list._deserialize_aws_json_1_1(
            data["S3Targets"]
        )
    if data.get("JdbcTargets") is not None:
        import capo_glue.types.jdbc_target_list

        out["jdbc_targets"] = (
            capo_glue.types.jdbc_target_list._deserialize_aws_json_1_1(
                data["JdbcTargets"]
            )
        )
    if data.get("MongoDBTargets") is not None:
        import capo_glue.types.mongo_db_target_list

        out["mongo_db_targets"] = (
            capo_glue.types.mongo_db_target_list._deserialize_aws_json_1_1(
                data["MongoDBTargets"]
            )
        )
    if data.get("DynamoDBTargets") is not None:
        import capo_glue.types.dynamo_db_target_list

        out["dynamo_db_targets"] = (
            capo_glue.types.dynamo_db_target_list._deserialize_aws_json_1_1(
                data["DynamoDBTargets"]
            )
        )
    if data.get("CatalogTargets") is not None:
        import capo_glue.types.catalog_target_list

        out["catalog_targets"] = (
            capo_glue.types.catalog_target_list._deserialize_aws_json_1_1(
                data["CatalogTargets"]
            )
        )
    if data.get("DeltaTargets") is not None:
        import capo_glue.types.delta_target_list

        out["delta_targets"] = (
            capo_glue.types.delta_target_list._deserialize_aws_json_1_1(
                data["DeltaTargets"]
            )
        )
    if data.get("IcebergTargets") is not None:
        import capo_glue.types.iceberg_target_list

        out["iceberg_targets"] = (
            capo_glue.types.iceberg_target_list._deserialize_aws_json_1_1(
                data["IcebergTargets"]
            )
        )
    if data.get("HudiTargets") is not None:
        import capo_glue.types.hudi_target_list

        out["hudi_targets"] = (
            capo_glue.types.hudi_target_list._deserialize_aws_json_1_1(
                data["HudiTargets"]
            )
        )
    if data.get("LineageTargets") is not None:
        import capo_glue.types.lineage_target_list

        out["lineage_targets"] = (
            capo_glue.types.lineage_target_list._deserialize_aws_json_1_1(
                data["LineageTargets"]
            )
        )
    return out
