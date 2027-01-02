"""Generated from Smithy shape ``com.amazonaws.elasticache#DescribeServerlessCachesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.serverless_cache_list
    import capo_elasticache.types.string


class DescribeServerlessCachesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_elasticache.types.string.String"]
    """<p>An optional marker returned from a prior request to support pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxResults.</p>"""
    serverless_caches: NotRequired[
        "capo_elasticache.types.serverless_cache_list.ServerlessCacheList"
    ]
    """<p>The serverless caches associated with a given description request.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeServerlessCachesResponse:
    out: DescribeServerlessCachesResponse = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_serverless_caches = el.find("ServerlessCaches")
    if child_serverless_caches is not None:
        import capo_elasticache.types.serverless_cache_list

        out["serverless_caches"] = (
            capo_elasticache.types.serverless_cache_list._deserialize_query(
                child_serverless_caches
            )
        )
    return out
