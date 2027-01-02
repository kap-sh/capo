"""Generated from Smithy shape ``com.amazonaws.outposts#ListQuotesOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.quote_summary_list_definition
    import capo_outposts.types.token


class ListQuotesOutput(TypedDict, closed=True):
    quotes: NotRequired[
        "capo_outposts.types.quote_summary_list_definition.QuoteSummaryListDefinition"
    ]
    """<p>Information about the quotes.</p>"""
    next_token: NotRequired["capo_outposts.types.token.Token"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListQuotesOutput:
    out: ListQuotesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Quotes") is not None:
        import capo_outposts.types.quote_summary_list_definition

        out["quotes"] = (
            capo_outposts.types.quote_summary_list_definition._deserialize_json(
                data["Quotes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListQuotesOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "quotes" in value:
        import capo_outposts.types.quote_summary_list_definition

        out["quotes"] = (
            capo_outposts.types.quote_summary_list_definition._redact_sensitive(
                value["quotes"]
            )
        )
    return out
