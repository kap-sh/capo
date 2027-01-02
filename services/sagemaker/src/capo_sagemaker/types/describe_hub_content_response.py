"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeHubContentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.document_schema_version
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.hub_arn
    import capo_sagemaker.types.hub_content_arn
    import capo_sagemaker.types.hub_content_dependency_list
    import capo_sagemaker.types.hub_content_description
    import capo_sagemaker.types.hub_content_display_name
    import capo_sagemaker.types.hub_content_document
    import capo_sagemaker.types.hub_content_markdown
    import capo_sagemaker.types.hub_content_name
    import capo_sagemaker.types.hub_content_search_keyword_list
    import capo_sagemaker.types.hub_content_status
    import capo_sagemaker.types.hub_content_support_status
    import capo_sagemaker.types.hub_content_type
    import capo_sagemaker.types.hub_content_version
    import capo_sagemaker.types.hub_name
    import capo_sagemaker.types.reference_min_version
    import capo_sagemaker.types.sage_maker_public_hub_content_arn
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.user_context


class DescribeHubContentResponse(TypedDict, closed=True):
    hub_content_name: NotRequired[
        "capo_sagemaker.types.hub_content_name.HubContentName"
    ]
    """<p>The name of the hub content.</p>"""
    hub_content_arn: NotRequired["capo_sagemaker.types.hub_content_arn.HubContentArn"]
    """<p>The Amazon Resource Name (ARN) of the hub content.</p>"""
    hub_content_version: NotRequired[
        "capo_sagemaker.types.hub_content_version.HubContentVersion"
    ]
    """<p>The version of the hub content.</p>"""
    hub_content_type: NotRequired[
        "capo_sagemaker.types.hub_content_type.HubContentType"
    ]
    """<p>The type of hub content.</p>"""
    document_schema_version: NotRequired[
        "capo_sagemaker.types.document_schema_version.DocumentSchemaVersion"
    ]
    """<p>The document schema version for the hub content.</p>"""
    hub_name: NotRequired["capo_sagemaker.types.hub_name.HubName"]
    """<p>The name of the hub that contains the content.</p>"""
    hub_arn: NotRequired["capo_sagemaker.types.hub_arn.HubArn"]
    """<p>The Amazon Resource Name (ARN) of the hub that contains the content. </p>"""
    hub_content_display_name: NotRequired[
        "capo_sagemaker.types.hub_content_display_name.HubContentDisplayName"
    ]
    """<p>The display name of the hub content.</p>"""
    hub_content_description: NotRequired[
        "capo_sagemaker.types.hub_content_description.HubContentDescription"
    ]
    """<p>A description of the hub content.</p>"""
    hub_content_markdown: NotRequired[
        "capo_sagemaker.types.hub_content_markdown.HubContentMarkdown"
    ]
    """<p>A string that provides a description of the hub content. This string can include links, tables, and standard markdown formating.</p>"""
    hub_content_document: NotRequired[
        "capo_sagemaker.types.hub_content_document.HubContentDocument"
    ]
    """<p>The hub content document that describes information about the hub content such as type, associated containers, scripts, and more.</p> <p>When you set <code>IncludedData</code> to <code>MetadataOnly</code> in the request, <code>HubContentDocument</code> holds only the document fields that a customer managed key doesn't protect, and can be an empty JSON object (<code>{}</code>). For JsonDoc content, SageMaker returns <code>SubType</code>, <code>ArtifactType</code>, and <code>Metadata</code>, and doesn't return <code>JsonContent</code>. For other content types, SageMaker returns at most the top-level <code>Metadata</code> object.</p> <p>To retrieve the complete document, set <code>IncludedData</code> to <code>AllData</code> or omit the parameter.</p>"""
    sage_maker_public_hub_content_arn: NotRequired[
        "capo_sagemaker.types.sage_maker_public_hub_content_arn.SageMakerPublicHubContentArn"
    ]
    """<p>The ARN of the public hub content.</p>"""
    reference_min_version: NotRequired[
        "capo_sagemaker.types.reference_min_version.ReferenceMinVersion"
    ]
    """<p>The minimum version of the hub content.</p>"""
    support_status: NotRequired[
        "capo_sagemaker.types.hub_content_support_status.HubContentSupportStatus"
    ]
    """<p>The support status of the hub content.</p>"""
    hub_content_search_keywords: NotRequired[
        "capo_sagemaker.types.hub_content_search_keyword_list.HubContentSearchKeywordList"
    ]
    """<p>The searchable keywords for the hub content.</p>"""
    hub_content_dependencies: NotRequired[
        "capo_sagemaker.types.hub_content_dependency_list.HubContentDependencyList"
    ]
    """<p>The location of any dependencies that the hub content has, such as scripts, model artifacts, datasets, or notebooks.</p>"""
    hub_content_status: NotRequired[
        "capo_sagemaker.types.hub_content_status.HubContentStatus"
    ]
    """<p>The status of the hub content.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>The failure reason if importing hub content failed.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that hub content was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The last modified time of the hub content.</p>"""
    created_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    """<p>Information about the user who created the hub content.</p>"""
    last_modified_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    """<p>Information about the user who last modified the hub content.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeHubContentResponse:
    out: DescribeHubContentResponse = {}  # type: ignore[typeddict-item]
    if data.get("HubContentName") is not None:
        out["hub_content_name"] = data["HubContentName"]
    if data.get("HubContentArn") is not None:
        out["hub_content_arn"] = data["HubContentArn"]
    if data.get("HubContentVersion") is not None:
        out["hub_content_version"] = data["HubContentVersion"]
    if data.get("HubContentType") is not None:
        import capo_sagemaker.types.hub_content_type

        out["hub_content_type"] = (
            capo_sagemaker.types.hub_content_type._deserialize_aws_json_1_1(
                data["HubContentType"]
            )
        )
    if data.get("DocumentSchemaVersion") is not None:
        out["document_schema_version"] = data["DocumentSchemaVersion"]
    if data.get("HubName") is not None:
        out["hub_name"] = data["HubName"]
    if data.get("HubArn") is not None:
        out["hub_arn"] = data["HubArn"]
    if data.get("HubContentDisplayName") is not None:
        out["hub_content_display_name"] = data["HubContentDisplayName"]
    if data.get("HubContentDescription") is not None:
        out["hub_content_description"] = data["HubContentDescription"]
    if data.get("HubContentMarkdown") is not None:
        out["hub_content_markdown"] = data["HubContentMarkdown"]
    if data.get("HubContentDocument") is not None:
        out["hub_content_document"] = data["HubContentDocument"]
    if data.get("SageMakerPublicHubContentArn") is not None:
        out["sage_maker_public_hub_content_arn"] = data["SageMakerPublicHubContentArn"]
    if data.get("ReferenceMinVersion") is not None:
        out["reference_min_version"] = data["ReferenceMinVersion"]
    if data.get("SupportStatus") is not None:
        import capo_sagemaker.types.hub_content_support_status

        out["support_status"] = (
            capo_sagemaker.types.hub_content_support_status._deserialize_aws_json_1_1(
                data["SupportStatus"]
            )
        )
    if data.get("HubContentSearchKeywords") is not None:
        import capo_sagemaker.types.hub_content_search_keyword_list

        out["hub_content_search_keywords"] = (
            capo_sagemaker.types.hub_content_search_keyword_list._deserialize_aws_json_1_1(
                data["HubContentSearchKeywords"]
            )
        )
    if data.get("HubContentDependencies") is not None:
        import capo_sagemaker.types.hub_content_dependency_list

        out["hub_content_dependencies"] = (
            capo_sagemaker.types.hub_content_dependency_list._deserialize_aws_json_1_1(
                data["HubContentDependencies"]
            )
        )
    if data.get("HubContentStatus") is not None:
        import capo_sagemaker.types.hub_content_status

        out["hub_content_status"] = (
            capo_sagemaker.types.hub_content_status._deserialize_aws_json_1_1(
                data["HubContentStatus"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("CreatedBy") is not None:
        import capo_sagemaker.types.user_context

        out["created_by"] = capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
            data["CreatedBy"]
        )
    if data.get("LastModifiedBy") is not None:
        import capo_sagemaker.types.user_context

        out["last_modified_by"] = (
            capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
                data["LastModifiedBy"]
            )
        )
    return out
