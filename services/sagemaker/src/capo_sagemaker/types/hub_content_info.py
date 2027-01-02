"""Generated from Smithy shape ``com.amazonaws.sagemaker#HubContentInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.document_schema_version
    import capo_sagemaker.types.hub_content_arn
    import capo_sagemaker.types.hub_content_description
    import capo_sagemaker.types.hub_content_display_name
    import capo_sagemaker.types.hub_content_name
    import capo_sagemaker.types.hub_content_search_keyword_list
    import capo_sagemaker.types.hub_content_status
    import capo_sagemaker.types.hub_content_support_status
    import capo_sagemaker.types.hub_content_type
    import capo_sagemaker.types.hub_content_version
    import capo_sagemaker.types.sage_maker_public_hub_content_arn
    import capo_sagemaker.types.timestamp


class HubContentInfo(TypedDict, closed=True):
    hub_content_name: NotRequired[
        "capo_sagemaker.types.hub_content_name.HubContentName"
    ]
    """<p>The name of the hub content.</p>"""
    hub_content_arn: NotRequired["capo_sagemaker.types.hub_content_arn.HubContentArn"]
    """<p>The Amazon Resource Name (ARN) of the hub content.</p>"""
    sage_maker_public_hub_content_arn: NotRequired[
        "capo_sagemaker.types.sage_maker_public_hub_content_arn.SageMakerPublicHubContentArn"
    ]
    """<p>The ARN of the public hub content.</p>"""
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
    """<p>The version of the hub content document schema.</p>"""
    hub_content_display_name: NotRequired[
        "capo_sagemaker.types.hub_content_display_name.HubContentDisplayName"
    ]
    """<p>The display name of the hub content.</p>"""
    hub_content_description: NotRequired[
        "capo_sagemaker.types.hub_content_description.HubContentDescription"
    ]
    """<p>A description of the hub content.</p>"""
    support_status: NotRequired[
        "capo_sagemaker.types.hub_content_support_status.HubContentSupportStatus"
    ]
    """<p>The support status of the hub content.</p>"""
    hub_content_search_keywords: NotRequired[
        "capo_sagemaker.types.hub_content_search_keyword_list.HubContentSearchKeywordList"
    ]
    """<p>The searchable keywords for the hub content.</p>"""
    hub_content_status: NotRequired[
        "capo_sagemaker.types.hub_content_status.HubContentStatus"
    ]
    """<p>The status of the hub content.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the hub content was created.</p>"""
    original_creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time when the hub content was originally created, before any updates or revisions.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HubContentInfo:
    out: HubContentInfo = {}  # type: ignore[typeddict-item]
    if data.get("HubContentName") is not None:
        out["hub_content_name"] = data["HubContentName"]
    if data.get("HubContentArn") is not None:
        out["hub_content_arn"] = data["HubContentArn"]
    if data.get("SageMakerPublicHubContentArn") is not None:
        out["sage_maker_public_hub_content_arn"] = data["SageMakerPublicHubContentArn"]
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
    if data.get("HubContentDisplayName") is not None:
        out["hub_content_display_name"] = data["HubContentDisplayName"]
    if data.get("HubContentDescription") is not None:
        out["hub_content_description"] = data["HubContentDescription"]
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
    if data.get("HubContentStatus") is not None:
        import capo_sagemaker.types.hub_content_status

        out["hub_content_status"] = (
            capo_sagemaker.types.hub_content_status._deserialize_aws_json_1_1(
                data["HubContentStatus"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("OriginalCreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["original_creation_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["OriginalCreationTime"]
            )
        )
    return out
