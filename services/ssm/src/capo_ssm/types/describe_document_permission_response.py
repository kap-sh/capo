"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeDocumentPermissionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.account_id_list
    import capo_ssm.types.account_sharing_info_list
    import capo_ssm.types.next_token


class DescribeDocumentPermissionResponse(TypedDict, closed=True):
    account_ids: NotRequired["capo_ssm.types.account_id_list.AccountIdList"]
    """<p>The account IDs that have permission to use this document. The ID can be either an Amazon Web Services account number or <code>all</code>.</p>"""
    account_sharing_info_list: NotRequired[
        "capo_ssm.types.account_sharing_info_list.AccountSharingInfoList"
    ]
    """<p>A list of Amazon Web Services accounts where the current document is shared and the version shared with each account.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDocumentPermissionResponse:
    out: DescribeDocumentPermissionResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccountIds") is not None:
        import capo_ssm.types.account_id_list

        out["account_ids"] = capo_ssm.types.account_id_list._deserialize_aws_json_1_1(
            data["AccountIds"]
        )
    if data.get("AccountSharingInfoList") is not None:
        import capo_ssm.types.account_sharing_info_list

        out["account_sharing_info_list"] = (
            capo_ssm.types.account_sharing_info_list._deserialize_aws_json_1_1(
                data["AccountSharingInfoList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
