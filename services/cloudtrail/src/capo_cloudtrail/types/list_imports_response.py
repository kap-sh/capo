"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListImportsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.imports_list
    import capo_cloudtrail.types.pagination_token


class ListImportsResponse(TypedDict, closed=True):
    imports: NotRequired["capo_cloudtrail.types.imports_list.ImportsList"]
    """<p> The list of returned imports. </p>"""
    next_token: NotRequired["capo_cloudtrail.types.pagination_token.PaginationToken"]
    """<p> A token you can use to get the next page of import results. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListImportsResponse:
    out: ListImportsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Imports") is not None:
        import capo_cloudtrail.types.imports_list

        out["imports"] = capo_cloudtrail.types.imports_list._deserialize_aws_json_1_1(
            data["Imports"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
