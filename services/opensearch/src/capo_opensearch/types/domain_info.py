"""Generated from Smithy shape ``com.amazonaws.opensearch#DomainInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.engine_type


class DomainInfo(TypedDict, closed=True):
    domain_name: NotRequired["capo_opensearch.types.domain_name.DomainName"]
    """<p>Name of the domain.</p>"""
    engine_type: NotRequired["capo_opensearch.types.engine_type.EngineType"]
    """<p>The type of search engine that the domain is running.<code>OpenSearch</code> for an OpenSearch engine, or <code>Elasticsearch</code> for a legacy Elasticsearch OSS engine.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainInfo:
    out: DomainInfo = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("EngineType") is not None:
        import capo_opensearch.types.engine_type

        out["engine_type"] = capo_opensearch.types.engine_type._deserialize_json(
            data["EngineType"]
        )
    return out
