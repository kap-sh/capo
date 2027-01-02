"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetResolverQueryLogConfigAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_query_log_config_association


class GetResolverQueryLogConfigAssociationResponse(TypedDict, closed=True):
    resolver_query_log_config_association: NotRequired[
        "capo_route53resolver.types.resolver_query_log_config_association.ResolverQueryLogConfigAssociation"
    ]
    """<p>Information about the Resolver query logging configuration association that you specified in a <code>GetQueryLogConfigAssociation</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetResolverQueryLogConfigAssociationResponse:
    out: GetResolverQueryLogConfigAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverQueryLogConfigAssociation") is not None:
        import capo_route53resolver.types.resolver_query_log_config_association

        out["resolver_query_log_config_association"] = (
            capo_route53resolver.types.resolver_query_log_config_association._deserialize_aws_json_1_1(
                data["ResolverQueryLogConfigAssociation"]
            )
        )
    return out
