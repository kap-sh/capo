"""Generated from Smithy shape ``com.amazonaws.glue#ListGlossaryTermsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.glossary_term_item_list
    import capo_glue.types.token


class ListGlossaryTermsResponse(TypedDict, closed=True):
    items: NotRequired["capo_glue.types.glossary_term_item_list.GlossaryTermItemList"]
    """<p>The list of glossary term items.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, present if the current segment is not the last.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListGlossaryTermsResponse:
    out: ListGlossaryTermsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_glue.types.glossary_term_item_list

        out["items"] = (
            capo_glue.types.glossary_term_item_list._deserialize_aws_json_1_1(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
