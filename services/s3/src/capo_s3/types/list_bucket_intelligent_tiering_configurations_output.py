"""Generated from Smithy shape ``com.amazonaws.s3#ListBucketIntelligentTieringConfigurationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.intelligent_tiering_configuration_list
    import capo_s3.types.is_truncated
    import capo_s3.types.next_token
    import capo_s3.types.token


class ListBucketIntelligentTieringConfigurationsOutput(TypedDict, closed=True):
    is_truncated: NotRequired["capo_s3.types.is_truncated.IsTruncated"]
    """<p>Indicates whether the returned list of analytics configurations is complete. A value of <code>true</code> indicates that the list is not complete and the <code>NextContinuationToken</code> will be provided for a subsequent request.</p>"""
    continuation_token: NotRequired["capo_s3.types.token.Token"]
    """<p>The <code>ContinuationToken</code> that represents a placeholder from where this request should begin.</p>"""
    next_continuation_token: NotRequired["capo_s3.types.next_token.NextToken"]
    """<p>The marker used to continue this inventory configuration listing. Use the <code>NextContinuationToken</code> from this response to continue the listing in a subsequent request. The continuation token is an opaque value that Amazon S3 understands.</p>"""
    intelligent_tiering_configuration_list: NotRequired[
        "capo_s3.types.intelligent_tiering_configuration_list.IntelligentTieringConfigurationList"
    ]
    """<p>The list of S3 Intelligent-Tiering configurations for a bucket.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListBucketIntelligentTieringConfigurationsOutput:
    out: ListBucketIntelligentTieringConfigurationsOutput = {}  # type: ignore[typeddict-item]
    child_is_truncated = el.find("IsTruncated")
    if child_is_truncated is not None:
        out["is_truncated"] = (child_is_truncated.text or "").lower() == "true"
    child_continuation_token = el.find("ContinuationToken")
    if child_continuation_token is not None:
        out["continuation_token"] = str(child_continuation_token.text or "")
    child_next_continuation_token = el.find("NextContinuationToken")
    if child_next_continuation_token is not None:
        out["next_continuation_token"] = str(child_next_continuation_token.text or "")
    if el.find("IntelligentTieringConfiguration") is not None:
        import capo_s3.types.intelligent_tiering_configuration_list

        out["intelligent_tiering_configuration_list"] = (
            capo_s3.types.intelligent_tiering_configuration_list._deserialize_xml_flat(
                el, "IntelligentTieringConfiguration"
            )
        )
    return out
