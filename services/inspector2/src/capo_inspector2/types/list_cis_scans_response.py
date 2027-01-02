"""Generated from Smithy shape ``com.amazonaws.inspector2#ListCisScansResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cis_scan_list
    import capo_inspector2.types.next_token


class ListCisScansResponse(TypedDict, closed=True):
    scans: NotRequired["capo_inspector2.types.cis_scan_list.CisScanList"]
    """<p>The CIS scans.</p>"""
    next_token: NotRequired["capo_inspector2.types.next_token.NextToken"]
    """<p>The pagination token from a previous request that's used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCisScansResponse:
    out: ListCisScansResponse = {}  # type: ignore[typeddict-item]
    if data.get("scans") is not None:
        import capo_inspector2.types.cis_scan_list

        out["scans"] = capo_inspector2.types.cis_scan_list._deserialize_json(
            data["scans"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
