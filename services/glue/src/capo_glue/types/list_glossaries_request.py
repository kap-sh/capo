"""Generated from Smithy shape ``com.amazonaws.glue#ListGlossariesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.glossary_max_results
    import capo_glue.types.token


class ListGlossariesRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_glue.types.glossary_max_results.GlossaryMaxResults"]
    """<p>The maximum number of results to return in the response.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if this is a continuation call.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListGlossariesRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
