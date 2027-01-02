"""Generated from Smithy shape ``com.amazonaws.cloudhsm#ListHapgsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.hapg_list
    import capo_cloudhsm.types.pagination_token


class ListHapgsResponse(TypedDict, closed=True):
    hapg_list: "capo_cloudhsm.types.hapg_list.HapgList"
    """<p>The list of high-availability partition groups.</p>"""
    next_token: NotRequired["capo_cloudhsm.types.pagination_token.PaginationToken"]
    """<p>If not null, more results are available. Pass this value to <code>ListHapgs</code> to retrieve the next set of items.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListHapgsResponse:
    out: ListHapgsResponse = {}  # type: ignore[typeddict-item]
    if data.get("HapgList") is not None:
        import capo_cloudhsm.types.hapg_list

        out["hapg_list"] = capo_cloudhsm.types.hapg_list._deserialize_aws_json_1_1(
            data["HapgList"]
        )
    else:
        out["hapg_list"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
