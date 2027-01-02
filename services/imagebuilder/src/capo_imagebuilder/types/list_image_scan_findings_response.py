"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ListImageScanFindingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_scan_findings_list
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.pagination_token


class ListImageScanFindingsResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    findings: NotRequired[
        "capo_imagebuilder.types.image_scan_findings_list.ImageScanFindingsList"
    ]
    """<p>The image scan findings for your account that meet your request filter criteria.</p>"""
    next_token: NotRequired["capo_imagebuilder.types.pagination_token.PaginationToken"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListImageScanFindingsResponse:
    out: ListImageScanFindingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("findings") is not None:
        import capo_imagebuilder.types.image_scan_findings_list

        out["findings"] = (
            capo_imagebuilder.types.image_scan_findings_list._deserialize_json(
                data["findings"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
