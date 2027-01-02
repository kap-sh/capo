"""Generated from Smithy shape ``com.amazonaws.route53resolver#ResolverQueryLogConfigAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_query_log_config_association_error
    import capo_route53resolver.types.resolver_query_log_config_association_error_message
    import capo_route53resolver.types.resolver_query_log_config_association_status
    import capo_route53resolver.types.resource_id
    import capo_route53resolver.types.rfc3339_time_string


class ResolverQueryLogConfigAssociation(TypedDict, closed=True):
    id: NotRequired["capo_route53resolver.types.resource_id.ResourceId"]
    """<p>The ID of the query logging association.</p>"""
    resolver_query_log_config_id: NotRequired[
        "capo_route53resolver.types.resource_id.ResourceId"
    ]
    """<p>The ID of the query logging configuration that a VPC is associated with.</p>"""
    resource_id: NotRequired["capo_route53resolver.types.resource_id.ResourceId"]
    """<p>The ID of the Amazon VPC that is associated with the query logging configuration.</p>"""
    status: NotRequired[
        "capo_route53resolver.types.resolver_query_log_config_association_status.ResolverQueryLogConfigAssociationStatus"
    ]
    """<p>The status of the specified query logging association. Valid values include the following:</p> <ul> <li> <p> <code>CREATING</code>: Resolver is creating an association between an Amazon VPC and a query logging configuration.</p> </li> <li> <p> <code>ACTIVE</code>: The association between an Amazon VPC and a query logging configuration was successfully created. Resolver is logging queries that originate in the specified VPC.</p> </li> <li> <p> <code>DELETING</code>: Resolver is deleting this query logging association.</p> </li> <li> <p> <code>FAILED</code>: Resolver either couldn't create or couldn't delete the query logging association.</p> </li> </ul>"""
    error: NotRequired[
        "capo_route53resolver.types.resolver_query_log_config_association_error.ResolverQueryLogConfigAssociationError"
    ]
    """<p>If the value of <code>Status</code> is <code>FAILED</code>, the value of <code>Error</code> indicates the cause:</p> <ul> <li> <p> <code>DESTINATION_NOT_FOUND</code>: The specified destination (for example, an Amazon S3 bucket) was deleted.</p> </li> <li> <p> <code>ACCESS_DENIED</code>: Permissions don't allow sending logs to the destination.</p> </li> </ul> <p>If the value of <code>Status</code> is a value other than <code>FAILED</code>, <code>Error</code> is null. </p>"""
    error_message: NotRequired[
        "capo_route53resolver.types.resolver_query_log_config_association_error_message.ResolverQueryLogConfigAssociationErrorMessage"
    ]
    """<p>Contains additional information about the error. If the value or <code>Error</code> is null, the value of <code>ErrorMessage</code> also is null.</p>"""
    creation_time: NotRequired[
        "capo_route53resolver.types.rfc3339_time_string.Rfc3339TimeString"
    ]
    """<p>The date and time that the VPC was associated with the query logging configuration, in Unix time format and Coordinated Universal Time (UTC).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResolverQueryLogConfigAssociation:
    out: ResolverQueryLogConfigAssociation = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ResolverQueryLogConfigId") is not None:
        out["resolver_query_log_config_id"] = data["ResolverQueryLogConfigId"]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("Status") is not None:
        import capo_route53resolver.types.resolver_query_log_config_association_status

        out["status"] = (
            capo_route53resolver.types.resolver_query_log_config_association_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Error") is not None:
        import capo_route53resolver.types.resolver_query_log_config_association_error

        out["error"] = (
            capo_route53resolver.types.resolver_query_log_config_association_error._deserialize_aws_json_1_1(
                data["Error"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("CreationTime") is not None:
        out["creation_time"] = data["CreationTime"]
    return out
