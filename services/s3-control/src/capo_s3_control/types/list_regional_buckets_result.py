"""Generated from Smithy shape ``com.amazonaws.s3control#ListRegionalBucketsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.non_empty_max_length1024_string
    import capo_s3_control.types.regional_bucket_list


class ListRegionalBucketsResult(TypedDict, closed=True):
    regional_bucket_list: NotRequired[
        "capo_s3_control.types.regional_bucket_list.RegionalBucketList"
    ]
    """<p></p>"""
    next_token: NotRequired[
        "capo_s3_control.types.non_empty_max_length1024_string.NonEmptyMaxLength1024String"
    ]
    """<p> <code>NextToken</code> is sent when <code>isTruncated</code> is true, which means there are more buckets that can be listed. The next list requests to Amazon S3 can be continued with this <code>NextToken</code>. <code>NextToken</code> is obfuscated and is not a real key.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListRegionalBucketsResult:
    out: ListRegionalBucketsResult = {}  # type: ignore[typeddict-item]
    child_regional_bucket_list = el.find("RegionalBucketList")
    if child_regional_bucket_list is not None:
        import capo_s3_control.types.regional_bucket_list

        out["regional_bucket_list"] = (
            capo_s3_control.types.regional_bucket_list._deserialize_xml(
                child_regional_bucket_list
            )
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
