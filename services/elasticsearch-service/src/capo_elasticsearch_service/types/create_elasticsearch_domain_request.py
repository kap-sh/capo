"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CreateElasticsearchDomainRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.advanced_options
    import capo_elasticsearch_service.types.advanced_security_options_input
    import capo_elasticsearch_service.types.auto_tune_options_input
    import capo_elasticsearch_service.types.automated_snapshot_pause_request_options
    import capo_elasticsearch_service.types.catalog_options
    import capo_elasticsearch_service.types.cognito_options
    import capo_elasticsearch_service.types.deployment_strategy_options
    import capo_elasticsearch_service.types.domain_endpoint_options
    import capo_elasticsearch_service.types.domain_engine_mode
    import capo_elasticsearch_service.types.domain_name
    import capo_elasticsearch_service.types.domain_use_case
    import capo_elasticsearch_service.types.ebs_options
    import capo_elasticsearch_service.types.elasticsearch_cluster_config
    import capo_elasticsearch_service.types.elasticsearch_version_string
    import capo_elasticsearch_service.types.encryption_at_rest_options
    import capo_elasticsearch_service.types.log_publishing_options
    import capo_elasticsearch_service.types.node_to_node_encryption_options
    import capo_elasticsearch_service.types.policy_document
    import capo_elasticsearch_service.types.snapshot_options
    import capo_elasticsearch_service.types.tag_list
    import capo_elasticsearch_service.types.vpc_options


class CreateElasticsearchDomainRequest(TypedDict, closed=True):
    domain_name: "capo_elasticsearch_service.types.domain_name.DomainName"
    """<p>The name of the Elasticsearch domain that you are creating. Domain names are unique across the domains owned by an account within an AWS region. Domain names must start with a lowercase letter and can contain the following characters: a-z (lowercase), 0-9, and - (hyphen).</p>"""
    elasticsearch_version: NotRequired[
        "capo_elasticsearch_service.types.elasticsearch_version_string.ElasticsearchVersionString"
    ]
    """<p>String of format X.Y to specify version for the Elasticsearch domain eg. "1.5" or "2.3". For more information, see <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomains" target="_blank">Creating Elasticsearch Domains</a> in the <i>Amazon Elasticsearch Service Developer Guide</i>.</p>"""
    elasticsearch_cluster_config: NotRequired[
        "capo_elasticsearch_service.types.elasticsearch_cluster_config.ElasticsearchClusterConfig"
    ]
    """<p>Configuration options for an Elasticsearch domain. Specifies the instance type and number of instances in the domain cluster. </p>"""
    ebs_options: NotRequired["capo_elasticsearch_service.types.ebs_options.EBSOptions"]
    """<p>Options to enable, disable and specify the type and size of EBS storage volumes. </p>"""
    access_policies: NotRequired[
        "capo_elasticsearch_service.types.policy_document.PolicyDocument"
    ]
    """<p> IAM access policy as a JSON-formatted string.</p>"""
    snapshot_options: NotRequired[
        "capo_elasticsearch_service.types.snapshot_options.SnapshotOptions"
    ]
    """<p>Option to set time, in UTC format, of the daily automated snapshot. Default value is 0 hours. </p>"""
    vpc_options: NotRequired["capo_elasticsearch_service.types.vpc_options.VPCOptions"]
    """<p>Options to specify the subnets and security groups for VPC endpoint. For more information, see <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-vpc.html#es-creating-vpc" target="_blank">Creating a VPC</a> in <i>VPC Endpoints for Amazon Elasticsearch Service Domains</i></p>"""
    cognito_options: NotRequired[
        "capo_elasticsearch_service.types.cognito_options.CognitoOptions"
    ]
    """<p>Options to specify the Cognito user and identity pools for Kibana authentication. For more information, see <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-cognito-auth.html" target="_blank">Amazon Cognito Authentication for Kibana</a>.</p>"""
    encryption_at_rest_options: NotRequired[
        "capo_elasticsearch_service.types.encryption_at_rest_options.EncryptionAtRestOptions"
    ]
    """<p>Specifies the Encryption At Rest Options.</p>"""
    node_to_node_encryption_options: NotRequired[
        "capo_elasticsearch_service.types.node_to_node_encryption_options.NodeToNodeEncryptionOptions"
    ]
    """<p>Specifies the NodeToNodeEncryptionOptions.</p>"""
    advanced_options: NotRequired[
        "capo_elasticsearch_service.types.advanced_options.AdvancedOptions"
    ]
    """<p> Option to allow references to indices in an HTTP request body. Must be <code>false</code> when configuring access to individual sub-resources. By default, the value is <code>true</code>. See <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomain-configure-advanced-options" target="_blank">Configuration Advanced Options</a> for more information.</p>"""
    log_publishing_options: NotRequired[
        "capo_elasticsearch_service.types.log_publishing_options.LogPublishingOptions"
    ]
    """<p>Map of <code>LogType</code> and <code>LogPublishingOption</code>, each containing options to publish a given type of Elasticsearch log.</p>"""
    catalog_options: NotRequired[
        "capo_elasticsearch_service.types.catalog_options.CatalogOptions"
    ]
    """<p>Options for publishing the domain's data to a data catalog, such as a service-managed Amazon S3 Tables catalog.</p>"""
    domain_endpoint_options: NotRequired[
        "capo_elasticsearch_service.types.domain_endpoint_options.DomainEndpointOptions"
    ]
    """<p>Options to specify configuration that will be applied to the domain endpoint.</p>"""
    advanced_security_options: NotRequired[
        "capo_elasticsearch_service.types.advanced_security_options_input.AdvancedSecurityOptionsInput"
    ]
    """<p>Specifies advanced security options.</p>"""
    auto_tune_options: NotRequired[
        "capo_elasticsearch_service.types.auto_tune_options_input.AutoTuneOptionsInput"
    ]
    """<p>Specifies Auto-Tune options.</p>"""
    tag_list: NotRequired["capo_elasticsearch_service.types.tag_list.TagList"]
    """<p>A list of <code>Tag</code> added during domain creation.</p>"""
    deployment_strategy_options: NotRequired[
        "capo_elasticsearch_service.types.deployment_strategy_options.DeploymentStrategyOptions"
    ]
    """<p>Specifies the deployment strategy options.</p>"""
    automated_snapshot_pause_options: NotRequired[
        "capo_elasticsearch_service.types.automated_snapshot_pause_request_options.AutomatedSnapshotPauseRequestOptions"
    ]
    """<p>Specifies the automated snapshot pause options for the domain.</p> <important> <p>Suspending snapshots reduces data protection. You cannot restore your domain to points in time when snapshots are suspended. Use this feature only for short-term operational needs such as migrations or maintenance windows.</p> </important> <p>Maximum suspension duration: 3 days.</p>"""
    use_case: NotRequired[
        "capo_elasticsearch_service.types.domain_use_case.DomainUseCase"
    ]
    """<p>The primary use case for the domain. For valid values, see <code>DomainUseCase</code>.</p>"""
    engine_mode: NotRequired[
        "capo_elasticsearch_service.types.domain_engine_mode.DomainEngineMode"
    ]
    """<p>The engine mode for the domain. For valid values and requirements, see <code>DomainEngineMode</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateElasticsearchDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    if "elasticsearch_version" in value:
        out["ElasticsearchVersion"] = value["elasticsearch_version"]
    if "elasticsearch_cluster_config" in value:
        import capo_elasticsearch_service.types.elasticsearch_cluster_config

        out["ElasticsearchClusterConfig"] = (
            capo_elasticsearch_service.types.elasticsearch_cluster_config._serialize_json(
                value["elasticsearch_cluster_config"]
            )
        )
    if "ebs_options" in value:
        import capo_elasticsearch_service.types.ebs_options

        out["EBSOptions"] = (
            capo_elasticsearch_service.types.ebs_options._serialize_json(
                value["ebs_options"]
            )
        )
    if "access_policies" in value:
        out["AccessPolicies"] = value["access_policies"]
    if "snapshot_options" in value:
        import capo_elasticsearch_service.types.snapshot_options

        out["SnapshotOptions"] = (
            capo_elasticsearch_service.types.snapshot_options._serialize_json(
                value["snapshot_options"]
            )
        )
    if "vpc_options" in value:
        import capo_elasticsearch_service.types.vpc_options

        out["VPCOptions"] = (
            capo_elasticsearch_service.types.vpc_options._serialize_json(
                value["vpc_options"]
            )
        )
    if "cognito_options" in value:
        import capo_elasticsearch_service.types.cognito_options

        out["CognitoOptions"] = (
            capo_elasticsearch_service.types.cognito_options._serialize_json(
                value["cognito_options"]
            )
        )
    if "encryption_at_rest_options" in value:
        import capo_elasticsearch_service.types.encryption_at_rest_options

        out["EncryptionAtRestOptions"] = (
            capo_elasticsearch_service.types.encryption_at_rest_options._serialize_json(
                value["encryption_at_rest_options"]
            )
        )
    if "node_to_node_encryption_options" in value:
        import capo_elasticsearch_service.types.node_to_node_encryption_options

        out["NodeToNodeEncryptionOptions"] = (
            capo_elasticsearch_service.types.node_to_node_encryption_options._serialize_json(
                value["node_to_node_encryption_options"]
            )
        )
    if "advanced_options" in value:
        import capo_elasticsearch_service.types.advanced_options

        out["AdvancedOptions"] = (
            capo_elasticsearch_service.types.advanced_options._serialize_json(
                value["advanced_options"]
            )
        )
    if "log_publishing_options" in value:
        import capo_elasticsearch_service.types.log_publishing_options

        out["LogPublishingOptions"] = (
            capo_elasticsearch_service.types.log_publishing_options._serialize_json(
                value["log_publishing_options"]
            )
        )
    if "catalog_options" in value:
        import capo_elasticsearch_service.types.catalog_options

        out["CatalogOptions"] = (
            capo_elasticsearch_service.types.catalog_options._serialize_json(
                value["catalog_options"]
            )
        )
    if "domain_endpoint_options" in value:
        import capo_elasticsearch_service.types.domain_endpoint_options

        out["DomainEndpointOptions"] = (
            capo_elasticsearch_service.types.domain_endpoint_options._serialize_json(
                value["domain_endpoint_options"]
            )
        )
    if "advanced_security_options" in value:
        import capo_elasticsearch_service.types.advanced_security_options_input

        out["AdvancedSecurityOptions"] = (
            capo_elasticsearch_service.types.advanced_security_options_input._serialize_json(
                value["advanced_security_options"]
            )
        )
    if "auto_tune_options" in value:
        import capo_elasticsearch_service.types.auto_tune_options_input

        out["AutoTuneOptions"] = (
            capo_elasticsearch_service.types.auto_tune_options_input._serialize_json(
                value["auto_tune_options"]
            )
        )
    if "tag_list" in value:
        import capo_elasticsearch_service.types.tag_list

        out["TagList"] = capo_elasticsearch_service.types.tag_list._serialize_json(
            value["tag_list"]
        )
    if "deployment_strategy_options" in value:
        import capo_elasticsearch_service.types.deployment_strategy_options

        out["DeploymentStrategyOptions"] = (
            capo_elasticsearch_service.types.deployment_strategy_options._serialize_json(
                value["deployment_strategy_options"]
            )
        )
    if "automated_snapshot_pause_options" in value:
        import capo_elasticsearch_service.types.automated_snapshot_pause_request_options

        out["AutomatedSnapshotPauseOptions"] = (
            capo_elasticsearch_service.types.automated_snapshot_pause_request_options._serialize_json(
                value["automated_snapshot_pause_options"]
            )
        )
    if "use_case" in value:
        import capo_elasticsearch_service.types.domain_use_case

        out["UseCase"] = (
            capo_elasticsearch_service.types.domain_use_case._serialize_json(
                value["use_case"]
            )
        )
    if "engine_mode" in value:
        import capo_elasticsearch_service.types.domain_engine_mode

        out["EngineMode"] = (
            capo_elasticsearch_service.types.domain_engine_mode._serialize_json(
                value["engine_mode"]
            )
        )
    return out


def _redact_sensitive(value: CreateElasticsearchDomainRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "advanced_security_options" in value:
        import capo_elasticsearch_service.types.advanced_security_options_input

        out["advanced_security_options"] = (
            capo_elasticsearch_service.types.advanced_security_options_input._redact_sensitive(
                value["advanced_security_options"]
            )
        )
    return out
