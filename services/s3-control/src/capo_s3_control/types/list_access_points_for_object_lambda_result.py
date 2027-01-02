"""Generated from Smithy shape ``com.amazonaws.s3control#ListAccessPointsForObjectLambdaResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.non_empty_max_length1024_string
    import capo_s3_control.types.object_lambda_access_point_list


class ListAccessPointsForObjectLambdaResult(TypedDict, closed=True):
    object_lambda_access_point_list: NotRequired[
        "capo_s3_control.types.object_lambda_access_point_list.ObjectLambdaAccessPointList"
    ]
    """<p>Returns list of Object Lambda Access Points.</p>"""
    next_token: NotRequired[
        "capo_s3_control.types.non_empty_max_length1024_string.NonEmptyMaxLength1024String"
    ]
    """<p>If the list has more access points than can be returned in one call to this API, this field contains a continuation token that you can provide in subsequent calls to this API to retrieve additional access points.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListAccessPointsForObjectLambdaResult:
    out: ListAccessPointsForObjectLambdaResult = {}  # type: ignore[typeddict-item]
    child_object_lambda_access_point_list = el.find("ObjectLambdaAccessPointList")
    if child_object_lambda_access_point_list is not None:
        import capo_s3_control.types.object_lambda_access_point_list

        out["object_lambda_access_point_list"] = (
            capo_s3_control.types.object_lambda_access_point_list._deserialize_xml(
                child_object_lambda_access_point_list
            )
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
