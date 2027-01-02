"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListImportsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.draft_bot_version
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.import_summary_list
    import capo_lex_models_v2.types.locale_id
    import capo_lex_models_v2.types.next_token


class ListImportsResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier assigned by Amazon Lex to the bot.</p>"""
    bot_version: NotRequired[
        "capo_lex_models_v2.types.draft_bot_version.DraftBotVersion"
    ]
    """<p>The version of the bot that was imported. It will always be <code>DRAFT</code>.</p>"""
    import_summaries: NotRequired[
        "capo_lex_models_v2.types.import_summary_list.ImportSummaryList"
    ]
    """<p>Summary information for the imports that meet the filter criteria specified in the request. The length of the list is specified in the <code>maxResults</code> parameter. If there are more imports available, the <code>nextToken</code> field contains a token to get the next page of results.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>A token that indicates whether there are more results to return in a response to the <code>ListImports</code> operation. If the <code>nextToken</code> field is present, you send the contents as the <code>nextToken</code> parameter of a <code>ListImports</code> operation request to get the next page of results.</p>"""
    locale_id: NotRequired["capo_lex_models_v2.types.locale_id.LocaleId"]
    """<p>The locale specified in the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListImportsResponse:
    out: ListImportsResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("importSummaries") is not None:
        import capo_lex_models_v2.types.import_summary_list

        out["import_summaries"] = (
            capo_lex_models_v2.types.import_summary_list._deserialize_json(
                data["importSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    return out
