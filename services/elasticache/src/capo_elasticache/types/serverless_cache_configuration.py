"""Generated from Smithy shape ``com.amazonaws.elasticache#ServerlessCacheConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.string


class ServerlessCacheConfiguration(TypedDict, closed=True):
    serverless_cache_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The identifier of a serverless cache.</p>"""
    engine: NotRequired["capo_elasticache.types.string.String"]
    """<p>The engine that the serverless cache is configured with.</p>"""
    major_engine_version: NotRequired["capo_elasticache.types.string.String"]
    """<p>The engine version number that the serverless cache is configured with.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ServerlessCacheConfiguration:
    out: ServerlessCacheConfiguration = {}  # type: ignore[typeddict-item]
    child_serverless_cache_name = el.find("ServerlessCacheName")
    if child_serverless_cache_name is not None:
        out["serverless_cache_name"] = str(child_serverless_cache_name.text or "")
    child_engine = el.find("Engine")
    if child_engine is not None:
        out["engine"] = str(child_engine.text or "")
    child_major_engine_version = el.find("MajorEngineVersion")
    if child_major_engine_version is not None:
        out["major_engine_version"] = str(child_major_engine_version.text or "")
    return out
