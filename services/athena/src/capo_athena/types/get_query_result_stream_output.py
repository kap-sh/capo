"""Generated from Smithy shape ``com.amazonaws.athena#GetQueryResultStreamOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.accept_ranges_string
    import capo_athena.types.content_range_string
    import capo_athena.types.content_type_string
    import capo_athena.types.results_blob


class GetQueryResultStreamOutput(TypedDict, closed=True):
    body: "capo_athena.types.results_blob.ResultsBlob"
    """<p>The raw binary stream of query result data.</p>"""
    content_type: NotRequired["capo_athena.types.content_type_string.ContentTypeString"]
    """<p>The MIME type of the result data.</p>"""
    content_range: NotRequired[
        "capo_athena.types.content_range_string.ContentRangeString"
    ]
    """<p>The content range for partial responses (HTTP 206).</p>"""
    accept_ranges: NotRequired[
        "capo_athena.types.accept_ranges_string.AcceptRangesString"
    ]
    """<p>Indicates the server accepts byte-range requests. Value: <code>bytes</code>.</p>"""


def _redact_sensitive(value: GetQueryResultStreamOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "body" in value:
        out["body"] = "*** Streaming Data Redacted ***"
    return out
