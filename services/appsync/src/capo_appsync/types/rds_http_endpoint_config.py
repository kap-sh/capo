"""Generated from Smithy shape ``com.amazonaws.appsync#RdsHttpEndpointConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.string


class RdsHttpEndpointConfig(TypedDict, closed=True):
    aws_region: NotRequired["capo_appsync.types.string.String"]
    """<p>Amazon Web Services Region for Amazon RDS HTTP endpoint.</p>"""
    db_cluster_identifier: NotRequired["capo_appsync.types.string.String"]
    """<p>Amazon RDS cluster Amazon Resource Name (ARN).</p>"""
    database_name: NotRequired["capo_appsync.types.string.String"]
    """<p>Logical database name.</p>"""
    schema: NotRequired["capo_appsync.types.string.String"]
    """<p>Logical schema name.</p>"""
    aws_secret_store_arn: NotRequired["capo_appsync.types.string.String"]
    """<p>Amazon Web Services secret store Amazon Resource Name (ARN) for database credentials.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RdsHttpEndpointConfig) -> dict:
    out: dict = {}
    if "aws_region" in value:
        out["awsRegion"] = value["aws_region"]
    if "db_cluster_identifier" in value:
        out["dbClusterIdentifier"] = value["db_cluster_identifier"]
    if "database_name" in value:
        out["databaseName"] = value["database_name"]
    if "schema" in value:
        out["schema"] = value["schema"]
    if "aws_secret_store_arn" in value:
        out["awsSecretStoreArn"] = value["aws_secret_store_arn"]
    return out


def _deserialize_json(data: dict) -> RdsHttpEndpointConfig:
    out: RdsHttpEndpointConfig = {}  # type: ignore[typeddict-item]
    if data.get("awsRegion") is not None:
        out["aws_region"] = data["awsRegion"]
    if data.get("dbClusterIdentifier") is not None:
        out["db_cluster_identifier"] = data["dbClusterIdentifier"]
    if data.get("databaseName") is not None:
        out["database_name"] = data["databaseName"]
    if data.get("schema") is not None:
        out["schema"] = data["schema"]
    if data.get("awsSecretStoreArn") is not None:
        out["aws_secret_store_arn"] = data["awsSecretStoreArn"]
    return out
