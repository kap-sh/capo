"""Generated from Smithy shape ``com.amazonaws.socialmessaging#ListWhatsAppMessageTemplatesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.next_token
    import capo_socialmessaging.types.template_summary_list


class ListWhatsAppMessageTemplatesOutput(TypedDict, closed=True):
    templates: NotRequired[
        "capo_socialmessaging.types.template_summary_list.TemplateSummaryList"
    ]
    """<p>A list of template summaries.</p>"""
    next_token: NotRequired["capo_socialmessaging.types.next_token.NextToken"]
    """<p>The token to retrieve the next page of results, if any.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWhatsAppMessageTemplatesOutput:
    out: ListWhatsAppMessageTemplatesOutput = {}  # type: ignore[typeddict-item]
    if data.get("templates") is not None:
        import capo_socialmessaging.types.template_summary_list

        out["templates"] = (
            capo_socialmessaging.types.template_summary_list._deserialize_json(
                data["templates"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
