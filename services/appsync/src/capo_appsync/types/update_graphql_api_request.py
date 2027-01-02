"""Generated from Smithy shape ``com.amazonaws.appsync#UpdateGraphqlApiRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.additional_authentication_providers
    import capo_appsync.types.authentication_type
    import capo_appsync.types.boolean
    import capo_appsync.types.enhanced_metrics_config
    import capo_appsync.types.graph_ql_api_introspection_config
    import capo_appsync.types.lambda_authorizer_config
    import capo_appsync.types.log_config
    import capo_appsync.types.open_id_connect_config
    import capo_appsync.types.query_depth_limit
    import capo_appsync.types.resolver_count_limit
    import capo_appsync.types.string
    import capo_appsync.types.user_pool_config


class UpdateGraphqlApiRequest(TypedDict, closed=True):
    api_id: "capo_appsync.types.string.String"
    """<p>The API ID.</p>"""
    name: "capo_appsync.types.string.String"
    """<p>The new name for the <code>GraphqlApi</code> object.</p>"""
    log_config: NotRequired["capo_appsync.types.log_config.LogConfig"]
    """<p>The Amazon CloudWatch Logs configuration for the <code>GraphqlApi</code> object.</p>"""
    authentication_type: "capo_appsync.types.authentication_type.AuthenticationType"
    """<p>The new authentication type for the <code>GraphqlApi</code> object.</p>"""
    user_pool_config: NotRequired["capo_appsync.types.user_pool_config.UserPoolConfig"]
    """<p>The new Amazon Cognito user pool configuration for the <code>~GraphqlApi</code> object.</p>"""
    open_id_connect_config: NotRequired[
        "capo_appsync.types.open_id_connect_config.OpenIDConnectConfig"
    ]
    """<p>The OpenID Connect configuration for the <code>GraphqlApi</code> object.</p>"""
    additional_authentication_providers: NotRequired[
        "capo_appsync.types.additional_authentication_providers.AdditionalAuthenticationProviders"
    ]
    """<p>A list of additional authentication providers for the <code>GraphqlApi</code> API.</p>"""
    xray_enabled: NotRequired["capo_appsync.types.boolean.Boolean"]
    """<p>A flag indicating whether to use X-Ray tracing for the <code>GraphqlApi</code>.</p>"""
    lambda_authorizer_config: NotRequired[
        "capo_appsync.types.lambda_authorizer_config.LambdaAuthorizerConfig"
    ]
    """<p>Configuration for Lambda function authorization.</p>"""
    merged_api_execution_role_arn: NotRequired["capo_appsync.types.string.String"]
    """<p>The Identity and Access Management service role ARN for a merged API. The AppSync service assumes this role on behalf of the Merged API to validate access to source APIs at runtime and to prompt the <code>AUTO_MERGE</code> to update the merged API endpoint with the source API changes automatically.</p>"""
    owner_contact: NotRequired["capo_appsync.types.string.String"]
    """<p>The owner contact information for an API resource.</p> <p>This field accepts any string input with a length of 0 - 256 characters.</p>"""
    introspection_config: NotRequired[
        "capo_appsync.types.graph_ql_api_introspection_config.GraphQLApiIntrospectionConfig"
    ]
    """<p>Sets the value of the GraphQL API to enable (<code>ENABLED</code>) or disable (<code>DISABLED</code>) introspection. If no value is provided, the introspection configuration will be set to <code>ENABLED</code> by default. This field will produce an error if the operation attempts to use the introspection feature while this field is disabled.</p> <p>For more information about introspection, see <a href="https://graphql.org/learn/introspection/">GraphQL introspection</a>.</p>"""
    query_depth_limit: NotRequired[
        "capo_appsync.types.query_depth_limit.QueryDepthLimit"
    ]
    """<p>The maximum depth a query can have in a single request. Depth refers to the amount of nested levels allowed in the body of query. The default value is <code>0</code> (or unspecified), which indicates there's no depth limit. If you set a limit, it can be between <code>1</code> and <code>75</code> nested levels. This field will produce a limit error if the operation falls out of bounds.</p> <p>Note that fields can still be set to nullable or non-nullable. If a non-nullable field produces an error, the error will be thrown upwards to the first nullable field available.</p>"""
    resolver_count_limit: NotRequired[
        "capo_appsync.types.resolver_count_limit.ResolverCountLimit"
    ]
    """<p>The maximum number of resolvers that can be invoked in a single request. The default value is <code>0</code> (or unspecified), which will set the limit to <code>10000</code>. When specified, the limit value can be between <code>1</code> and <code>10000</code>. This field will produce a limit error if the operation falls out of bounds.</p>"""
    enhanced_metrics_config: NotRequired[
        "capo_appsync.types.enhanced_metrics_config.EnhancedMetricsConfig"
    ]
    """<p>The <code>enhancedMetricsConfig</code> object.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateGraphqlApiRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "log_config" in value:
        import capo_appsync.types.log_config

        out["logConfig"] = capo_appsync.types.log_config._serialize_json(
            value["log_config"]
        )
    import capo_appsync.types.authentication_type

    out["authenticationType"] = capo_appsync.types.authentication_type._serialize_json(
        value["authentication_type"]
    )
    if "user_pool_config" in value:
        import capo_appsync.types.user_pool_config

        out["userPoolConfig"] = capo_appsync.types.user_pool_config._serialize_json(
            value["user_pool_config"]
        )
    if "open_id_connect_config" in value:
        import capo_appsync.types.open_id_connect_config

        out["openIDConnectConfig"] = (
            capo_appsync.types.open_id_connect_config._serialize_json(
                value["open_id_connect_config"]
            )
        )
    if "additional_authentication_providers" in value:
        import capo_appsync.types.additional_authentication_providers

        out["additionalAuthenticationProviders"] = (
            capo_appsync.types.additional_authentication_providers._serialize_json(
                value["additional_authentication_providers"]
            )
        )
    if "xray_enabled" in value:
        out["xrayEnabled"] = value["xray_enabled"]
    if "lambda_authorizer_config" in value:
        import capo_appsync.types.lambda_authorizer_config

        out["lambdaAuthorizerConfig"] = (
            capo_appsync.types.lambda_authorizer_config._serialize_json(
                value["lambda_authorizer_config"]
            )
        )
    if "merged_api_execution_role_arn" in value:
        out["mergedApiExecutionRoleArn"] = value["merged_api_execution_role_arn"]
    if "owner_contact" in value:
        out["ownerContact"] = value["owner_contact"]
    if "introspection_config" in value:
        import capo_appsync.types.graph_ql_api_introspection_config

        out["introspectionConfig"] = (
            capo_appsync.types.graph_ql_api_introspection_config._serialize_json(
                value["introspection_config"]
            )
        )
    if "query_depth_limit" in value:
        out["queryDepthLimit"] = value["query_depth_limit"]
    if "resolver_count_limit" in value:
        out["resolverCountLimit"] = value["resolver_count_limit"]
    if "enhanced_metrics_config" in value:
        import capo_appsync.types.enhanced_metrics_config

        out["enhancedMetricsConfig"] = (
            capo_appsync.types.enhanced_metrics_config._serialize_json(
                value["enhanced_metrics_config"]
            )
        )
    return out
