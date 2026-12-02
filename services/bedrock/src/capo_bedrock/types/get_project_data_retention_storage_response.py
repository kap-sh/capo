"""Generated from Smithy shape ``com.amazonaws.bedrock#GetProjectDataRetentionStorageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.data_retention_storage_configuration
    import capo_bedrock.types.data_retention_storage_destination
    import capo_bedrock.types.data_retention_storage_model_provider
    import capo_bedrock.types.data_retention_storage_resource_status
    import capo_bedrock.types.data_retention_storage_scope
    import capo_bedrock.types.project_arn
    import capo_bedrock.types.timestamp


class GetProjectDataRetentionStorageResponse(TypedDict, closed=True):
    scope: "capo_bedrock.types.data_retention_storage_scope.DataRetentionStorageScope"
    """<p>Scope addressed by the operation that returned this record.</p>"""
    model_provider: "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider"
    """<p>Model provider this configuration applies to.</p>"""
    storage_destination: "capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination"
    """<p>Where this record delivers retained data.</p>"""
    storage_configuration: NotRequired[
        "capo_bedrock.types.data_retention_storage_configuration.DataRetentionStorageConfiguration"
    ]
    """<p>The stored destination and key. Present only when storageDestination is customer_managed.</p>"""
    updated_at: "capo_bedrock.types.timestamp.Timestamp"
    """<p>Time the stored record last changed.</p>"""
    kms_key_status: NotRequired[
        "capo_bedrock.types.data_retention_storage_resource_status.DataRetentionStorageResourceStatus"
    ]
    """<p>Validation state of the KMS key. Present only when storageDestination is customer_managed.</p>"""
    s3_bucket_status: NotRequired[
        "capo_bedrock.types.data_retention_storage_resource_status.DataRetentionStorageResourceStatus"
    ]
    """<p>Validation state of the bucket. Present only when storageDestination is customer_managed.</p>"""
    project_arn: "capo_bedrock.types.project_arn.ProjectArn"
    """<p>ARN of the configured project.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetProjectDataRetentionStorageResponse) -> dict:
    out: dict = {}
    import capo_bedrock.types.data_retention_storage_scope

    out["scope"] = capo_bedrock.types.data_retention_storage_scope.serialize_json(
        value["scope"]
    )
    import capo_bedrock.types.data_retention_storage_model_provider

    out["modelProvider"] = (
        capo_bedrock.types.data_retention_storage_model_provider.serialize_json(
            value["model_provider"]
        )
    )
    import capo_bedrock.types.data_retention_storage_destination

    out["storageDestination"] = (
        capo_bedrock.types.data_retention_storage_destination.serialize_json(
            value["storage_destination"]
        )
    )
    if "storage_configuration" in value:
        import capo_bedrock.types.data_retention_storage_configuration

        out["storageConfiguration"] = (
            capo_bedrock.types.data_retention_storage_configuration.serialize_json(
                value["storage_configuration"]
            )
        )
    import capo_bedrock.types.timestamp

    out["updatedAt"] = capo_bedrock.types.timestamp.serialize_json(value["updated_at"])
    if "kms_key_status" in value:
        import capo_bedrock.types.data_retention_storage_resource_status

        out["kmsKeyStatus"] = (
            capo_bedrock.types.data_retention_storage_resource_status.serialize_json(
                value["kms_key_status"]
            )
        )
    if "s3_bucket_status" in value:
        import capo_bedrock.types.data_retention_storage_resource_status

        out["s3BucketStatus"] = (
            capo_bedrock.types.data_retention_storage_resource_status.serialize_json(
                value["s3_bucket_status"]
            )
        )
    out["projectArn"] = value["project_arn"]
    return out


def deserialize_json(data: dict) -> GetProjectDataRetentionStorageResponse:
    out: GetProjectDataRetentionStorageResponse = {}  # type: ignore[typeddict-item]
    if data.get("scope") is not None:
        import capo_bedrock.types.data_retention_storage_scope

        out["scope"] = capo_bedrock.types.data_retention_storage_scope.deserialize_json(
            data["scope"]
        )
    else:
        import typing

        out["scope"] = typing.cast(
            "capo_bedrock.types.data_retention_storage_scope.DataRetentionStorageScope",
            "",
        )
    if data.get("modelProvider") is not None:
        import capo_bedrock.types.data_retention_storage_model_provider

        out["model_provider"] = (
            capo_bedrock.types.data_retention_storage_model_provider.deserialize_json(
                data["modelProvider"]
            )
        )
    else:
        import typing

        out["model_provider"] = typing.cast(
            "capo_bedrock.types.data_retention_storage_model_provider.DataRetentionStorageModelProvider",
            "",
        )
    if data.get("storageDestination") is not None:
        import capo_bedrock.types.data_retention_storage_destination

        out["storage_destination"] = (
            capo_bedrock.types.data_retention_storage_destination.deserialize_json(
                data["storageDestination"]
            )
        )
    else:
        import typing

        out["storage_destination"] = typing.cast(
            "capo_bedrock.types.data_retention_storage_destination.DataRetentionStorageDestination",
            "",
        )
    if data.get("storageConfiguration") is not None:
        import capo_bedrock.types.data_retention_storage_configuration

        out["storage_configuration"] = (
            capo_bedrock.types.data_retention_storage_configuration.deserialize_json(
                data["storageConfiguration"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_bedrock.types.timestamp

        out["updated_at"] = capo_bedrock.types.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("kmsKeyStatus") is not None:
        import capo_bedrock.types.data_retention_storage_resource_status

        out["kms_key_status"] = (
            capo_bedrock.types.data_retention_storage_resource_status.deserialize_json(
                data["kmsKeyStatus"]
            )
        )
    if data.get("s3BucketStatus") is not None:
        import capo_bedrock.types.data_retention_storage_resource_status

        out["s3_bucket_status"] = (
            capo_bedrock.types.data_retention_storage_resource_status.deserialize_json(
                data["s3BucketStatus"]
            )
        )
    if data.get("projectArn") is not None:
        out["project_arn"] = data["projectArn"]
    else:
        out["project_arn"] = ""
    return out
