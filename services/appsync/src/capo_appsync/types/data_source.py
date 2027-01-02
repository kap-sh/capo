"""Generated from Smithy shape ``com.amazonaws.appsync#DataSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.data_source_level_metrics_config
    import capo_appsync.types.data_source_type
    import capo_appsync.types.dynamodb_data_source_config
    import capo_appsync.types.elasticsearch_data_source_config
    import capo_appsync.types.event_bridge_data_source_config
    import capo_appsync.types.http_data_source_config
    import capo_appsync.types.lambda_data_source_config
    import capo_appsync.types.open_search_service_data_source_config
    import capo_appsync.types.relational_database_data_source_config
    import capo_appsync.types.resource_name
    import capo_appsync.types.string


class DataSource(TypedDict, closed=True):
    data_source_arn: NotRequired["capo_appsync.types.string.String"]
    """<p>The data source Amazon Resource Name (ARN).</p>"""
    name: NotRequired["capo_appsync.types.resource_name.ResourceName"]
    """<p>The name of the data source.</p>"""
    description: NotRequired["capo_appsync.types.string.String"]
    """<p>The description of the data source.</p>"""
    type: NotRequired["capo_appsync.types.data_source_type.DataSourceType"]
    """<p>The type of the data source.</p> <ul> <li> <p> <b>AWS_LAMBDA</b>: The data source is an Lambda function.</p> </li> <li> <p> <b>AMAZON_DYNAMODB</b>: The data source is an Amazon DynamoDB table.</p> </li> <li> <p> <b>AMAZON_ELASTICSEARCH</b>: The data source is an Amazon OpenSearch Service domain.</p> </li> <li> <p> <b>AMAZON_OPENSEARCH_SERVICE</b>: The data source is an Amazon OpenSearch Service domain.</p> </li> <li> <p> <b>AMAZON_EVENTBRIDGE</b>: The data source is an Amazon EventBridge configuration.</p> </li> <li> <p> <b>AMAZON_BEDROCK_RUNTIME</b>: The data source is the Amazon Bedrock runtime.</p> </li> <li> <p> <b>NONE</b>: There is no data source. Use this type when you want to invoke a GraphQL operation without connecting to a data source, such as when you're performing data transformation with resolvers or invoking a subscription from a mutation.</p> </li> <li> <p> <b>HTTP</b>: The data source is an HTTP endpoint.</p> </li> <li> <p> <b>RELATIONAL_DATABASE</b>: The data source is a relational database.</p> </li> </ul>"""
    service_role_arn: NotRequired["capo_appsync.types.string.String"]
    """<p>The Identity and Access Management (IAM) service role Amazon Resource Name (ARN) for the data source. The system assumes this role when accessing the data source.</p>"""
    dynamodb_config: NotRequired[
        "capo_appsync.types.dynamodb_data_source_config.DynamodbDataSourceConfig"
    ]
    """<p>DynamoDB settings.</p>"""
    lambda_config: NotRequired[
        "capo_appsync.types.lambda_data_source_config.LambdaDataSourceConfig"
    ]
    """<p>Lambda settings.</p>"""
    elasticsearch_config: NotRequired[
        "capo_appsync.types.elasticsearch_data_source_config.ElasticsearchDataSourceConfig"
    ]
    """<p>Amazon OpenSearch Service settings.</p>"""
    open_search_service_config: NotRequired[
        "capo_appsync.types.open_search_service_data_source_config.OpenSearchServiceDataSourceConfig"
    ]
    """<p>Amazon OpenSearch Service settings.</p>"""
    http_config: NotRequired[
        "capo_appsync.types.http_data_source_config.HttpDataSourceConfig"
    ]
    """<p>HTTP endpoint settings.</p>"""
    relational_database_config: NotRequired[
        "capo_appsync.types.relational_database_data_source_config.RelationalDatabaseDataSourceConfig"
    ]
    """<p>Relational database settings.</p>"""
    event_bridge_config: NotRequired[
        "capo_appsync.types.event_bridge_data_source_config.EventBridgeDataSourceConfig"
    ]
    """<p>Amazon EventBridge settings.</p>"""
    metrics_config: NotRequired[
        "capo_appsync.types.data_source_level_metrics_config.DataSourceLevelMetricsConfig"
    ]
    """<p>Enables or disables enhanced data source metrics for specified data sources. Note that <code>metricsConfig</code> won't be used unless the <code>dataSourceLevelMetricsBehavior</code> value is set to <code>PER_DATA_SOURCE_METRICS</code>. If the <code>dataSourceLevelMetricsBehavior</code> is set to <code>FULL_REQUEST_DATA_SOURCE_METRICS</code> instead, <code>metricsConfig</code> will be ignored. However, you can still set its value.</p> <p> <code>metricsConfig</code> can be <code>ENABLED</code> or <code>DISABLED</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataSource:
    out: DataSource = {}  # type: ignore[typeddict-item]
    if data.get("dataSourceArn") is not None:
        out["data_source_arn"] = data["dataSourceArn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("type") is not None:
        import capo_appsync.types.data_source_type

        out["type"] = capo_appsync.types.data_source_type._deserialize_json(
            data["type"]
        )
    if data.get("serviceRoleArn") is not None:
        out["service_role_arn"] = data["serviceRoleArn"]
    if data.get("dynamodbConfig") is not None:
        import capo_appsync.types.dynamodb_data_source_config

        out["dynamodb_config"] = (
            capo_appsync.types.dynamodb_data_source_config._deserialize_json(
                data["dynamodbConfig"]
            )
        )
    if data.get("lambdaConfig") is not None:
        import capo_appsync.types.lambda_data_source_config

        out["lambda_config"] = (
            capo_appsync.types.lambda_data_source_config._deserialize_json(
                data["lambdaConfig"]
            )
        )
    if data.get("elasticsearchConfig") is not None:
        import capo_appsync.types.elasticsearch_data_source_config

        out["elasticsearch_config"] = (
            capo_appsync.types.elasticsearch_data_source_config._deserialize_json(
                data["elasticsearchConfig"]
            )
        )
    if data.get("openSearchServiceConfig") is not None:
        import capo_appsync.types.open_search_service_data_source_config

        out["open_search_service_config"] = (
            capo_appsync.types.open_search_service_data_source_config._deserialize_json(
                data["openSearchServiceConfig"]
            )
        )
    if data.get("httpConfig") is not None:
        import capo_appsync.types.http_data_source_config

        out["http_config"] = (
            capo_appsync.types.http_data_source_config._deserialize_json(
                data["httpConfig"]
            )
        )
    if data.get("relationalDatabaseConfig") is not None:
        import capo_appsync.types.relational_database_data_source_config

        out["relational_database_config"] = (
            capo_appsync.types.relational_database_data_source_config._deserialize_json(
                data["relationalDatabaseConfig"]
            )
        )
    if data.get("eventBridgeConfig") is not None:
        import capo_appsync.types.event_bridge_data_source_config

        out["event_bridge_config"] = (
            capo_appsync.types.event_bridge_data_source_config._deserialize_json(
                data["eventBridgeConfig"]
            )
        )
    if data.get("metricsConfig") is not None:
        import capo_appsync.types.data_source_level_metrics_config

        out["metrics_config"] = (
            capo_appsync.types.data_source_level_metrics_config._deserialize_json(
                data["metricsConfig"]
            )
        )
    return out
