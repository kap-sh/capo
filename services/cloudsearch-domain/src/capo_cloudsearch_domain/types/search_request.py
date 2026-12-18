"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#SearchRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.cursor
    import capo_cloudsearch_domain.types.expr
    import capo_cloudsearch_domain.types.facet
    import capo_cloudsearch_domain.types.filter_query
    import capo_cloudsearch_domain.types.highlight
    import capo_cloudsearch_domain.types.partial
    import capo_cloudsearch_domain.types.query
    import capo_cloudsearch_domain.types.query_options
    import capo_cloudsearch_domain.types.query_parser
    import capo_cloudsearch_domain.types.return_
    import capo_cloudsearch_domain.types.size
    import capo_cloudsearch_domain.types.sort
    import capo_cloudsearch_domain.types.start
    import capo_cloudsearch_domain.types.stat

SearchRequest = TypedDict(
    "SearchRequest",
    {
        "cursor": NotRequired["capo_cloudsearch_domain.types.cursor.Cursor"],
        "expr": NotRequired["capo_cloudsearch_domain.types.expr.Expr"],
        "facet": NotRequired["capo_cloudsearch_domain.types.facet.Facet"],
        "filter_query": NotRequired[
            "capo_cloudsearch_domain.types.filter_query.FilterQuery"
        ],
        "highlight": NotRequired["capo_cloudsearch_domain.types.highlight.Highlight"],
        "partial": NotRequired["capo_cloudsearch_domain.types.partial.Partial"],
        "query": "capo_cloudsearch_domain.types.query.Query",
        "query_options": NotRequired[
            "capo_cloudsearch_domain.types.query_options.QueryOptions"
        ],
        "query_parser": NotRequired[
            "capo_cloudsearch_domain.types.query_parser.QueryParser"
        ],
        "return": NotRequired["capo_cloudsearch_domain.types.return_.Return"],
        "size": NotRequired["capo_cloudsearch_domain.types.size.Size"],
        "sort": NotRequired["capo_cloudsearch_domain.types.sort.Sort"],
        "start": NotRequired["capo_cloudsearch_domain.types.start.Start"],
        "stats": NotRequired["capo_cloudsearch_domain.types.stat.Stat"],
    },
    closed=True,
)


# --- restJson1 ser/de ---
def serialize_json(value: SearchRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> SearchRequest:
    out: SearchRequest = {}  # type: ignore[typeddict-item]
    if data.get("cursor") is not None:
        out["cursor"] = data["cursor"]
    if data.get("expr") is not None:
        out["expr"] = data["expr"]
    if data.get("facet") is not None:
        out["facet"] = data["facet"]
    if data.get("filterQuery") is not None:
        out["filter_query"] = data["filterQuery"]
    if data.get("highlight") is not None:
        out["highlight"] = data["highlight"]
    if data.get("partial") is not None:
        out["partial"] = data["partial"]
    if data.get("query") is not None:
        out["query"] = data["query"]
    else:
        out["query"] = ""
    if data.get("queryOptions") is not None:
        out["query_options"] = data["queryOptions"]
    if data.get("queryParser") is not None:
        import capo_cloudsearch_domain.types.query_parser

        out["query_parser"] = (
            capo_cloudsearch_domain.types.query_parser.deserialize_json(
                data["queryParser"]
            )
        )
    if data.get("return") is not None:
        out["return"] = data["return"]
    if data.get("size") is not None:
        out["size"] = data["size"]
    if data.get("sort") is not None:
        out["sort"] = data["sort"]
    if data.get("start") is not None:
        out["start"] = data["start"]
    if data.get("stats") is not None:
        out["stats"] = data["stats"]
    return out
