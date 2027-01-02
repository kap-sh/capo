"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeHubContentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.hub_content_name
    import capo_sagemaker.types.hub_content_type
    import capo_sagemaker.types.hub_content_version
    import capo_sagemaker.types.hub_name_or_arn
    import capo_sagemaker.types.included_data


class DescribeHubContentRequest(TypedDict, closed=True):
    hub_name: NotRequired["capo_sagemaker.types.hub_name_or_arn.HubNameOrArn"]
    """<p>The name of the hub that contains the content to describe.</p>"""
    hub_content_type: NotRequired[
        "capo_sagemaker.types.hub_content_type.HubContentType"
    ]
    """<p>The type of content in the hub.</p>"""
    hub_content_name: NotRequired[
        "capo_sagemaker.types.hub_content_name.HubContentName"
    ]
    """<p>The name of the content to describe.</p>"""
    hub_content_version: NotRequired[
        "capo_sagemaker.types.hub_content_version.HubContentVersion"
    ]
    """<p>The version of the content to describe.</p>"""
    included_data: NotRequired["capo_sagemaker.types.included_data.IncludedData"]
    """<p>The hub content data to include in the response. Use this parameter to call <code>DescribeHubContent</code> without <code>kms:Decrypt</code> permission on the hub's customer managed key in KMS.</p> <ul> <li> <p> <code>AllData</code>: Returns the full hub content, including the full <code>HubContentDocument</code> and <code>HubContentMarkdown</code>. If the hub uses a customer managed key, you need <code>kms:Decrypt</code> permission on the key. This is the default.</p> </li> <li> <p> <code>MetadataOnly</code>: Returns a <code>HubContentDocument</code> that holds only the document fields that a customer managed key doesn't protect, and no <code>HubContentMarkdown</code>. For hub content encrypted with a customer managed key, it also returns no <code>HubContentDependencies</code>. The response includes every other member that <code>AllData</code> returns. This option makes no call to the key, so you don't need any KMS permission. For the document fields that it returns, see <code>HubContentDocument</code>.</p> </li> </ul> <p>If you don't specify a value, SageMaker returns <code>AllData</code>.</p> <p>If a hub that another account shares with you uses a customer managed key, SageMaker doesn't support <code>MetadataOnly</code> for DataSet content in that hub and returns a <code>ValidationException</code>. To read that content, set <code>IncludedData</code> to <code>AllData</code>. For that read, you need <code>kms:Decrypt</code> permission on the hub's customer managed key.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeHubContentRequest) -> dict:
    out: dict = {}
    if "hub_name" in value:
        out["HubName"] = value["hub_name"]
    if "hub_content_type" in value:
        import capo_sagemaker.types.hub_content_type

        out["HubContentType"] = (
            capo_sagemaker.types.hub_content_type._serialize_aws_json_1_1(
                value["hub_content_type"]
            )
        )
    if "hub_content_name" in value:
        out["HubContentName"] = value["hub_content_name"]
    if "hub_content_version" in value:
        out["HubContentVersion"] = value["hub_content_version"]
    if "included_data" in value:
        import capo_sagemaker.types.included_data

        out["IncludedData"] = (
            capo_sagemaker.types.included_data._serialize_aws_json_1_1(
                value["included_data"]
            )
        )
    return out
