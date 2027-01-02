"""Generated from Smithy shape ``com.amazonaws.cloudhsm#ListHsmsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.hsm_list
    import capo_cloudhsm.types.pagination_token


class ListHsmsResponse(TypedDict, closed=True):
    hsm_list: NotRequired["capo_cloudhsm.types.hsm_list.HsmList"]
    """<p>The list of ARNs that identify the HSMs.</p>"""
    next_token: NotRequired["capo_cloudhsm.types.pagination_token.PaginationToken"]
    """<p>If not null, more results are available. Pass this value to <code>ListHsms</code> to retrieve the next set of items.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListHsmsResponse:
    out: ListHsmsResponse = {}  # type: ignore[typeddict-item]
    if data.get("HsmList") is not None:
        import capo_cloudhsm.types.hsm_list

        out["hsm_list"] = capo_cloudhsm.types.hsm_list._deserialize_aws_json_1_1(
            data["HsmList"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
