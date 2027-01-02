"""Generated from Smithy shape ``com.amazonaws.mailmanager#GetArchiveSearchResultsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.rows_list


class GetArchiveSearchResultsResponse(TypedDict, closed=True):
    rows: NotRequired["capo_mailmanager.types.rows_list.RowsList"]
    """<p>The list of email result objects matching the search criteria.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetArchiveSearchResultsResponse:
    out: GetArchiveSearchResultsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rows") is not None:
        import capo_mailmanager.types.rows_list

        out["rows"] = capo_mailmanager.types.rows_list._deserialize_aws_json_1_0(
            data["Rows"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetArchiveSearchResultsResponse:
    out: GetArchiveSearchResultsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rows") is not None:
        import capo_mailmanager.types.rows_list

        out["rows"] = capo_mailmanager.types.rows_list._deserialize_cbor(data["Rows"])
    return out


def _redact_sensitive(value: GetArchiveSearchResultsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "rows" in value:
        import capo_mailmanager.types.rows_list

        out["rows"] = capo_mailmanager.types.rows_list._redact_sensitive(value["rows"])
    return out
