"""Generated from Smithy shape ``com.amazonaws.opensearch#GetApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.app_configs
    import capo_opensearch.types.application_name
    import capo_opensearch.types.application_status
    import capo_opensearch.types.arn
    import capo_opensearch.types.data_sources
    import capo_opensearch.types.iam_identity_center_options
    import capo_opensearch.types.id
    import capo_opensearch.types.kms_key_arn
    import capo_opensearch.types.string
    import capo_opensearch.types.timestamp


class GetApplicationResponse(TypedDict, closed=True):
    id: NotRequired["capo_opensearch.types.id.Id"]
    """<p>The unique identifier of the OpenSearch application.</p>"""
    arn: NotRequired["capo_opensearch.types.arn.ARN"]
    name: NotRequired["capo_opensearch.types.application_name.ApplicationName"]
    """<p>The name of the OpenSearch application.</p>"""
    endpoint: NotRequired["capo_opensearch.types.string.String"]
    """<p>The endpoint URL of the OpenSearch application.</p>"""
    status: NotRequired["capo_opensearch.types.application_status.ApplicationStatus"]
    """<p>The current status of the OpenSearch application. Possible values: <code>CREATING</code>, <code>UPDATING</code>, <code>DELETING</code>, <code>FAILED</code>, <code>ACTIVE</code>, and <code>DELETED</code>.</p>"""
    iam_identity_center_options: NotRequired[
        "capo_opensearch.types.iam_identity_center_options.IamIdentityCenterOptions"
    ]
    """<p>The IAM Identity Center settings configured for the OpenSearch application.</p>"""
    data_sources: NotRequired["capo_opensearch.types.data_sources.DataSources"]
    """<p>The data sources associated with the OpenSearch application.</p>"""
    app_configs: NotRequired["capo_opensearch.types.app_configs.AppConfigs"]
    """<p>The configuration settings of the OpenSearch application.</p>"""
    created_at: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The timestamp when the OpenSearch application was created.</p>"""
    last_updated_at: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The timestamp of the last update to the OpenSearch application.</p>"""
    kms_key_arn: NotRequired["capo_opensearch.types.kms_key_arn.KmsKeyArn"]
    """<p>The Amazon Resource Name (ARN) of the KMS key used to encrypt the application's data at rest.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetApplicationResponse:
    out: GetApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("endpoint") is not None:
        out["endpoint"] = data["endpoint"]
    if data.get("status") is not None:
        import capo_opensearch.types.application_status

        out["status"] = capo_opensearch.types.application_status._deserialize_json(
            data["status"]
        )
    if data.get("iamIdentityCenterOptions") is not None:
        import capo_opensearch.types.iam_identity_center_options

        out["iam_identity_center_options"] = (
            capo_opensearch.types.iam_identity_center_options._deserialize_json(
                data["iamIdentityCenterOptions"]
            )
        )
    if data.get("dataSources") is not None:
        import capo_opensearch.types.data_sources

        out["data_sources"] = capo_opensearch.types.data_sources._deserialize_json(
            data["dataSources"]
        )
    if data.get("appConfigs") is not None:
        import capo_opensearch.types.app_configs

        out["app_configs"] = capo_opensearch.types.app_configs._deserialize_json(
            data["appConfigs"]
        )
    if data.get("createdAt") is not None:
        import capo_opensearch.types.timestamp

        out["created_at"] = capo_opensearch.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_opensearch.types.timestamp

        out["last_updated_at"] = capo_opensearch.types.timestamp._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    return out
