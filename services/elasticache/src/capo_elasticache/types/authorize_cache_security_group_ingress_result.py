"""Generated from Smithy shape ``com.amazonaws.elasticache#AuthorizeCacheSecurityGroupIngressResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.cache_security_group


class AuthorizeCacheSecurityGroupIngressResult(TypedDict, closed=True):
    cache_security_group: NotRequired[
        "capo_elasticache.types.cache_security_group.CacheSecurityGroup"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AuthorizeCacheSecurityGroupIngressResult:
    out: AuthorizeCacheSecurityGroupIngressResult = {}  # type: ignore[typeddict-item]
    child_cache_security_group = el.find("CacheSecurityGroup")
    if child_cache_security_group is not None:
        import capo_elasticache.types.cache_security_group

        out["cache_security_group"] = (
            capo_elasticache.types.cache_security_group._deserialize_query(
                child_cache_security_group
            )
        )
    return out
