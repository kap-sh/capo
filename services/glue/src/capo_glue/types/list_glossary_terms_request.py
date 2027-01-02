"""Generated from Smithy shape ``com.amazonaws.glue#ListGlossaryTermsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.glossary_id
    import capo_glue.types.glossary_term_max_results
    import capo_glue.types.token


class ListGlossaryTermsRequest(TypedDict, closed=True):
    glossary_identifier: "capo_glue.types.glossary_id.GlossaryId"
    """<p>The unique identifier of the glossary whose terms to list.</p>"""
    max_results: NotRequired[
        "capo_glue.types.glossary_term_max_results.GlossaryTermMaxResults"
    ]
    """<p>The maximum number of results to return in the response.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if this is a continuation call.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListGlossaryTermsRequest) -> dict:
    out: dict = {}
    out["GlossaryIdentifier"] = value["glossary_identifier"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
