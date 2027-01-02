"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DomainInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.domain_name
    import capo_elasticsearch_service.types.engine_type


class DomainInfo(TypedDict, closed=True):
    domain_name: NotRequired["capo_elasticsearch_service.types.domain_name.DomainName"]
    """<p> Specifies the <code>DomainName</code>.</p>"""
    engine_type: NotRequired["capo_elasticsearch_service.types.engine_type.EngineType"]
    """<p> Specifies the <code>EngineType</code> of the domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainInfo:
    out: DomainInfo = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("EngineType") is not None:
        import capo_elasticsearch_service.types.engine_type

        out["engine_type"] = (
            capo_elasticsearch_service.types.engine_type._deserialize_json(
                data["EngineType"]
            )
        )
    return out
