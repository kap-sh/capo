"""Generated from Smithy shape ``com.amazonaws.datazone#ConnectionPropertiesPatch``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import SerializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.amazon_q_properties_patch
    import capo_datazone.types.athena_properties_patch
    import capo_datazone.types.git_properties_patch
    import capo_datazone.types.glue_properties_patch
    import capo_datazone.types.iam_properties_patch
    import capo_datazone.types.lakehouse_properties_patch
    import capo_datazone.types.mlflow_properties_patch
    import capo_datazone.types.redshift_properties_patch
    import capo_datazone.types.s3_properties_patch
    import capo_datazone.types.snowflake_properties_patch
    import capo_datazone.types.spark_emr_properties_patch
    import capo_datazone.types.vpc_properties_patch


class ConnectionPropertiesPatchAthenaPropertiesMember(TypedDict, closed=True):
    athenaProperties: (
        "capo_datazone.types.athena_properties_patch.AthenaPropertiesPatch"
    )


class ConnectionPropertiesPatchGluePropertiesMember(TypedDict, closed=True):
    glueProperties: "capo_datazone.types.glue_properties_patch.GluePropertiesPatch"


class ConnectionPropertiesPatchIamPropertiesMember(TypedDict, closed=True):
    iamProperties: "capo_datazone.types.iam_properties_patch.IamPropertiesPatch"


class ConnectionPropertiesPatchRedshiftPropertiesMember(TypedDict, closed=True):
    redshiftProperties: (
        "capo_datazone.types.redshift_properties_patch.RedshiftPropertiesPatch"
    )


class ConnectionPropertiesPatchSparkEmrPropertiesMember(TypedDict, closed=True):
    sparkEmrProperties: (
        "capo_datazone.types.spark_emr_properties_patch.SparkEmrPropertiesPatch"
    )


class ConnectionPropertiesPatchS3PropertiesMember(TypedDict, closed=True):
    s3Properties: "capo_datazone.types.s3_properties_patch.S3PropertiesPatch"


class ConnectionPropertiesPatchSnowflakePropertiesMember(TypedDict, closed=True):
    snowflakeProperties: (
        "capo_datazone.types.snowflake_properties_patch.SnowflakePropertiesPatch"
    )


class ConnectionPropertiesPatchAmazonQPropertiesMember(TypedDict, closed=True):
    amazonQProperties: (
        "capo_datazone.types.amazon_q_properties_patch.AmazonQPropertiesPatch"
    )


class ConnectionPropertiesPatchMlflowPropertiesMember(TypedDict, closed=True):
    mlflowProperties: (
        "capo_datazone.types.mlflow_properties_patch.MlflowPropertiesPatch"
    )


class ConnectionPropertiesPatchLakehousePropertiesMember(TypedDict, closed=True):
    lakehouseProperties: (
        "capo_datazone.types.lakehouse_properties_patch.LakehousePropertiesPatch"
    )


class ConnectionPropertiesPatchVpcPropertiesMember(TypedDict, closed=True):
    vpcProperties: "capo_datazone.types.vpc_properties_patch.VpcPropertiesPatch"


class ConnectionPropertiesPatchGitPropertiesMember(TypedDict, closed=True):
    gitProperties: "capo_datazone.types.git_properties_patch.GitPropertiesPatch"


ConnectionPropertiesPatch: TypeAlias = (
    ConnectionPropertiesPatchAthenaPropertiesMember
    | ConnectionPropertiesPatchGluePropertiesMember
    | ConnectionPropertiesPatchIamPropertiesMember
    | ConnectionPropertiesPatchRedshiftPropertiesMember
    | ConnectionPropertiesPatchSparkEmrPropertiesMember
    | ConnectionPropertiesPatchS3PropertiesMember
    | ConnectionPropertiesPatchSnowflakePropertiesMember
    | ConnectionPropertiesPatchAmazonQPropertiesMember
    | ConnectionPropertiesPatchMlflowPropertiesMember
    | ConnectionPropertiesPatchLakehousePropertiesMember
    | ConnectionPropertiesPatchVpcPropertiesMember
    | ConnectionPropertiesPatchGitPropertiesMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectionPropertiesPatch) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ConnectionPropertiesPatch: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "athenaProperties" in value:
        import capo_datazone.types.athena_properties_patch

        return {
            "athenaProperties": capo_datazone.types.athena_properties_patch._serialize_json(
                value["athenaProperties"]
            )
        }
    elif "glueProperties" in value:
        import capo_datazone.types.glue_properties_patch

        return {
            "glueProperties": capo_datazone.types.glue_properties_patch._serialize_json(
                value["glueProperties"]
            )
        }
    elif "iamProperties" in value:
        import capo_datazone.types.iam_properties_patch

        return {
            "iamProperties": capo_datazone.types.iam_properties_patch._serialize_json(
                value["iamProperties"]
            )
        }
    elif "redshiftProperties" in value:
        import capo_datazone.types.redshift_properties_patch

        return {
            "redshiftProperties": capo_datazone.types.redshift_properties_patch._serialize_json(
                value["redshiftProperties"]
            )
        }
    elif "sparkEmrProperties" in value:
        import capo_datazone.types.spark_emr_properties_patch

        return {
            "sparkEmrProperties": capo_datazone.types.spark_emr_properties_patch._serialize_json(
                value["sparkEmrProperties"]
            )
        }
    elif "s3Properties" in value:
        import capo_datazone.types.s3_properties_patch

        return {
            "s3Properties": capo_datazone.types.s3_properties_patch._serialize_json(
                value["s3Properties"]
            )
        }
    elif "snowflakeProperties" in value:
        import capo_datazone.types.snowflake_properties_patch

        return {
            "snowflakeProperties": capo_datazone.types.snowflake_properties_patch._serialize_json(
                value["snowflakeProperties"]
            )
        }
    elif "amazonQProperties" in value:
        import capo_datazone.types.amazon_q_properties_patch

        return {
            "amazonQProperties": capo_datazone.types.amazon_q_properties_patch._serialize_json(
                value["amazonQProperties"]
            )
        }
    elif "mlflowProperties" in value:
        import capo_datazone.types.mlflow_properties_patch

        return {
            "mlflowProperties": capo_datazone.types.mlflow_properties_patch._serialize_json(
                value["mlflowProperties"]
            )
        }
    elif "lakehouseProperties" in value:
        import capo_datazone.types.lakehouse_properties_patch

        return {
            "lakehouseProperties": capo_datazone.types.lakehouse_properties_patch._serialize_json(
                value["lakehouseProperties"]
            )
        }
    elif "vpcProperties" in value:
        import capo_datazone.types.vpc_properties_patch

        return {
            "vpcProperties": capo_datazone.types.vpc_properties_patch._serialize_json(
                value["vpcProperties"]
            )
        }
    elif "gitProperties" in value:
        import capo_datazone.types.git_properties_patch

        return {
            "gitProperties": capo_datazone.types.git_properties_patch._serialize_json(
                value["gitProperties"]
            )
        }
    else:
        raise SerializationError("ConnectionPropertiesPatch: no variant present")


def _redact_sensitive(value: ConnectionPropertiesPatch) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "glueProperties" in value:
        import capo_datazone.types.glue_properties_patch

        out["glueProperties"] = (
            capo_datazone.types.glue_properties_patch._redact_sensitive(
                value["glueProperties"]
            )
        )
    if "redshiftProperties" in value:
        import capo_datazone.types.redshift_properties_patch

        out["redshiftProperties"] = (
            capo_datazone.types.redshift_properties_patch._redact_sensitive(
                value["redshiftProperties"]
            )
        )
    if "snowflakeProperties" in value:
        import capo_datazone.types.snowflake_properties_patch

        out["snowflakeProperties"] = (
            capo_datazone.types.snowflake_properties_patch._redact_sensitive(
                value["snowflakeProperties"]
            )
        )
    return out
