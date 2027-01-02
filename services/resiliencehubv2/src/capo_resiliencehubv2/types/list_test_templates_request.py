"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListTestTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.max_results
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.test_template_source


class ListTestTemplatesRequest(TypedDict, closed=True):
    source: NotRequired[
        "capo_resiliencehubv2.types.test_template_source.TestTemplateSource"
    ]
    """<p>Filters the test templates by where they come from. If you don't specify a source, the operation returns test templates from all sources.</p>"""
    max_results: NotRequired["capo_resiliencehubv2.types.max_results.MaxResults"]
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListTestTemplatesRequest) -> dict:
    out: dict = {}
    return out
