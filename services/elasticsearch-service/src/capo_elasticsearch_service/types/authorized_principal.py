"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#AuthorizedPrincipal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.principal_type
    import capo_elasticsearch_service.types.string


class AuthorizedPrincipal(TypedDict, closed=True):
    principal_type: NotRequired[
        "capo_elasticsearch_service.types.principal_type.PrincipalType"
    ]
    """<p>The type of principal.</p>"""
    principal: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>The IAM principal that is allowed access to the domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuthorizedPrincipal:
    out: AuthorizedPrincipal = {}  # type: ignore[typeddict-item]
    if data.get("PrincipalType") is not None:
        import capo_elasticsearch_service.types.principal_type

        out["principal_type"] = (
            capo_elasticsearch_service.types.principal_type._deserialize_json(
                data["PrincipalType"]
            )
        )
    if data.get("Principal") is not None:
        out["principal"] = data["Principal"]
    return out
