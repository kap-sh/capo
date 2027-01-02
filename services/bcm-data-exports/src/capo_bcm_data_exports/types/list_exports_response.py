"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#ListExportsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.export_reference_list
    import capo_bcm_data_exports.types.next_page_token


class ListExportsResponse(TypedDict, closed=True):
    exports: NotRequired[
        "capo_bcm_data_exports.types.export_reference_list.ExportReferenceList"
    ]
    """<p>The details of the exports, including name and export status.</p>"""
    next_token: NotRequired["capo_bcm_data_exports.types.next_page_token.NextPageToken"]
    """<p>The token to retrieve the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListExportsResponse:
    out: ListExportsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Exports") is not None:
        import capo_bcm_data_exports.types.export_reference_list

        out["exports"] = (
            capo_bcm_data_exports.types.export_reference_list._deserialize_aws_json_1_1(
                data["Exports"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
