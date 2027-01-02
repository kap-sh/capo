"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListImportFailuresResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.import_failure_list
    import capo_cloudtrail.types.pagination_token


class ListImportFailuresResponse(TypedDict, closed=True):
    failures: NotRequired["capo_cloudtrail.types.import_failure_list.ImportFailureList"]
    """<p> Contains information about the import failures. </p>"""
    next_token: NotRequired["capo_cloudtrail.types.pagination_token.PaginationToken"]
    """<p> A token you can use to get the next page of results. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListImportFailuresResponse:
    out: ListImportFailuresResponse = {}  # type: ignore[typeddict-item]
    if data.get("Failures") is not None:
        import capo_cloudtrail.types.import_failure_list

        out["failures"] = (
            capo_cloudtrail.types.import_failure_list._deserialize_aws_json_1_1(
                data["Failures"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
