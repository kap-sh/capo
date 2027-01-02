"""Generated from Smithy shape ``com.amazonaws.opensearch#CreateApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.app_configs
    import capo_opensearch.types.application_name
    import capo_opensearch.types.arn
    import capo_opensearch.types.data_sources
    import capo_opensearch.types.iam_identity_center_options
    import capo_opensearch.types.id
    import capo_opensearch.types.kms_key_arn
    import capo_opensearch.types.tag_list
    import capo_opensearch.types.timestamp


class CreateApplicationResponse(TypedDict, closed=True):
    id: NotRequired["capo_opensearch.types.id.Id"]
    """<p>The unique identifier assigned to the OpenSearch application.</p>"""
    name: NotRequired["capo_opensearch.types.application_name.ApplicationName"]
    """<p>The name of the OpenSearch application.</p>"""
    arn: NotRequired["capo_opensearch.types.arn.ARN"]
    data_sources: NotRequired["capo_opensearch.types.data_sources.DataSources"]
    """<p>The data sources linked to the OpenSearch application.</p>"""
    iam_identity_center_options: NotRequired[
        "capo_opensearch.types.iam_identity_center_options.IamIdentityCenterOptions"
    ]
    """<p>The IAM Identity Center settings configured for the OpenSearch application.</p>"""
    app_configs: NotRequired["capo_opensearch.types.app_configs.AppConfigs"]
    """<p>Configuration settings for the OpenSearch application, including administrative options.</p>"""
    tag_list: NotRequired["capo_opensearch.types.tag_list.TagList"]
    created_at: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The timestamp indicating when the OpenSearch application was created.</p>"""
    kms_key_arn: NotRequired["capo_opensearch.types.kms_key_arn.KmsKeyArn"]
    """<p>The Amazon Resource Name (ARN) of the KMS key used to encrypt the application's data at rest.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateApplicationResponse:
    out: CreateApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("dataSources") is not None:
        import capo_opensearch.types.data_sources

        out["data_sources"] = capo_opensearch.types.data_sources._deserialize_json(
            data["dataSources"]
        )
    if data.get("iamIdentityCenterOptions") is not None:
        import capo_opensearch.types.iam_identity_center_options

        out["iam_identity_center_options"] = (
            capo_opensearch.types.iam_identity_center_options._deserialize_json(
                data["iamIdentityCenterOptions"]
            )
        )
    if data.get("appConfigs") is not None:
        import capo_opensearch.types.app_configs

        out["app_configs"] = capo_opensearch.types.app_configs._deserialize_json(
            data["appConfigs"]
        )
    if data.get("tagList") is not None:
        import capo_opensearch.types.tag_list

        out["tag_list"] = capo_opensearch.types.tag_list._deserialize_json(
            data["tagList"]
        )
    if data.get("createdAt") is not None:
        import capo_opensearch.types.timestamp

        out["created_at"] = capo_opensearch.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    return out
