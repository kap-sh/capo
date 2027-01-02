"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsOpenSearchServiceDomainDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_open_search_service_domain_advanced_security_options_details
    import capo_securityhub.types.aws_open_search_service_domain_cluster_config_details
    import capo_securityhub.types.aws_open_search_service_domain_domain_endpoint_options_details
    import capo_securityhub.types.aws_open_search_service_domain_encryption_at_rest_options_details
    import capo_securityhub.types.aws_open_search_service_domain_log_publishing_options_details
    import capo_securityhub.types.aws_open_search_service_domain_node_to_node_encryption_options_details
    import capo_securityhub.types.aws_open_search_service_domain_service_software_options_details
    import capo_securityhub.types.aws_open_search_service_domain_vpc_options_details
    import capo_securityhub.types.field_map
    import capo_securityhub.types.non_empty_string


class AwsOpenSearchServiceDomainDetails(TypedDict, closed=True):
    arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the OpenSearch Service domain.</p>"""
    access_policies: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>IAM policy document that specifies the access policies for the OpenSearch Service domain.</p>"""
    domain_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the endpoint.</p>"""
    id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The identifier of the domain.</p>"""
    domain_endpoint: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The domain endpoint.</p>"""
    engine_version: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The version of the domain engine.</p>"""
    encryption_at_rest_options: NotRequired[
        "capo_securityhub.types.aws_open_search_service_domain_encryption_at_rest_options_details.AwsOpenSearchServiceDomainEncryptionAtRestOptionsDetails"
    ]
    """<p>Details about the configuration for encryption at rest.</p>"""
    node_to_node_encryption_options: NotRequired[
        "capo_securityhub.types.aws_open_search_service_domain_node_to_node_encryption_options_details.AwsOpenSearchServiceDomainNodeToNodeEncryptionOptionsDetails"
    ]
    """<p>Details about the configuration for node-to-node encryption.</p>"""
    service_software_options: NotRequired[
        "capo_securityhub.types.aws_open_search_service_domain_service_software_options_details.AwsOpenSearchServiceDomainServiceSoftwareOptionsDetails"
    ]
    """<p>Information about the status of a domain relative to the latest service software.</p>"""
    cluster_config: NotRequired[
        "capo_securityhub.types.aws_open_search_service_domain_cluster_config_details.AwsOpenSearchServiceDomainClusterConfigDetails"
    ]
    """<p>Details about the configuration of an OpenSearch cluster.</p>"""
    domain_endpoint_options: NotRequired[
        "capo_securityhub.types.aws_open_search_service_domain_domain_endpoint_options_details.AwsOpenSearchServiceDomainDomainEndpointOptionsDetails"
    ]
    """<p>Additional options for the domain endpoint.</p>"""
    vpc_options: NotRequired[
        "capo_securityhub.types.aws_open_search_service_domain_vpc_options_details.AwsOpenSearchServiceDomainVpcOptionsDetails"
    ]
    """<p>Information that OpenSearch Service derives based on <code>VPCOptions</code> for the domain.</p>"""
    log_publishing_options: NotRequired[
        "capo_securityhub.types.aws_open_search_service_domain_log_publishing_options_details.AwsOpenSearchServiceDomainLogPublishingOptionsDetails"
    ]
    """<p>Configures the CloudWatch Logs to publish for the OpenSearch domain.</p>"""
    domain_endpoints: NotRequired["capo_securityhub.types.field_map.FieldMap"]
    """<p>The domain endpoints. Used if the OpenSearch domain resides in a VPC.</p> <p>This is a map of key-value pairs. The key is always <code>vpc</code>. The value is the endpoint.</p>"""
    advanced_security_options: NotRequired[
        "capo_securityhub.types.aws_open_search_service_domain_advanced_security_options_details.AwsOpenSearchServiceDomainAdvancedSecurityOptionsDetails"
    ]
    """<p>Specifies options for fine-grained access control. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsOpenSearchServiceDomainDetails) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "access_policies" in value:
        out["AccessPolicies"] = value["access_policies"]
    if "domain_name" in value:
        out["DomainName"] = value["domain_name"]
    if "id" in value:
        out["Id"] = value["id"]
    if "domain_endpoint" in value:
        out["DomainEndpoint"] = value["domain_endpoint"]
    if "engine_version" in value:
        out["EngineVersion"] = value["engine_version"]
    if "encryption_at_rest_options" in value:
        import capo_securityhub.types.aws_open_search_service_domain_encryption_at_rest_options_details

        out["EncryptionAtRestOptions"] = (
            capo_securityhub.types.aws_open_search_service_domain_encryption_at_rest_options_details._serialize_json(
                value["encryption_at_rest_options"]
            )
        )
    if "node_to_node_encryption_options" in value:
        import capo_securityhub.types.aws_open_search_service_domain_node_to_node_encryption_options_details

        out["NodeToNodeEncryptionOptions"] = (
            capo_securityhub.types.aws_open_search_service_domain_node_to_node_encryption_options_details._serialize_json(
                value["node_to_node_encryption_options"]
            )
        )
    if "service_software_options" in value:
        import capo_securityhub.types.aws_open_search_service_domain_service_software_options_details

        out["ServiceSoftwareOptions"] = (
            capo_securityhub.types.aws_open_search_service_domain_service_software_options_details._serialize_json(
                value["service_software_options"]
            )
        )
    if "cluster_config" in value:
        import capo_securityhub.types.aws_open_search_service_domain_cluster_config_details

        out["ClusterConfig"] = (
            capo_securityhub.types.aws_open_search_service_domain_cluster_config_details._serialize_json(
                value["cluster_config"]
            )
        )
    if "domain_endpoint_options" in value:
        import capo_securityhub.types.aws_open_search_service_domain_domain_endpoint_options_details

        out["DomainEndpointOptions"] = (
            capo_securityhub.types.aws_open_search_service_domain_domain_endpoint_options_details._serialize_json(
                value["domain_endpoint_options"]
            )
        )
    if "vpc_options" in value:
        import capo_securityhub.types.aws_open_search_service_domain_vpc_options_details

        out["VpcOptions"] = (
            capo_securityhub.types.aws_open_search_service_domain_vpc_options_details._serialize_json(
                value["vpc_options"]
            )
        )
    if "log_publishing_options" in value:
        import capo_securityhub.types.aws_open_search_service_domain_log_publishing_options_details

        out["LogPublishingOptions"] = (
            capo_securityhub.types.aws_open_search_service_domain_log_publishing_options_details._serialize_json(
                value["log_publishing_options"]
            )
        )
    if "domain_endpoints" in value:
        import capo_securityhub.types.field_map

        out["DomainEndpoints"] = capo_securityhub.types.field_map._serialize_json(
            value["domain_endpoints"]
        )
    if "advanced_security_options" in value:
        import capo_securityhub.types.aws_open_search_service_domain_advanced_security_options_details

        out["AdvancedSecurityOptions"] = (
            capo_securityhub.types.aws_open_search_service_domain_advanced_security_options_details._serialize_json(
                value["advanced_security_options"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsOpenSearchServiceDomainDetails:
    out: AwsOpenSearchServiceDomainDetails = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("AccessPolicies") is not None:
        out["access_policies"] = data["AccessPolicies"]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("DomainEndpoint") is not None:
        out["domain_endpoint"] = data["DomainEndpoint"]
    if data.get("EngineVersion") is not None:
        out["engine_version"] = data["EngineVersion"]
    if data.get("EncryptionAtRestOptions") is not None:
        import capo_securityhub.types.aws_open_search_service_domain_encryption_at_rest_options_details

        out["encryption_at_rest_options"] = (
            capo_securityhub.types.aws_open_search_service_domain_encryption_at_rest_options_details._deserialize_json(
                data["EncryptionAtRestOptions"]
            )
        )
    if data.get("NodeToNodeEncryptionOptions") is not None:
        import capo_securityhub.types.aws_open_search_service_domain_node_to_node_encryption_options_details

        out["node_to_node_encryption_options"] = (
            capo_securityhub.types.aws_open_search_service_domain_node_to_node_encryption_options_details._deserialize_json(
                data["NodeToNodeEncryptionOptions"]
            )
        )
    if data.get("ServiceSoftwareOptions") is not None:
        import capo_securityhub.types.aws_open_search_service_domain_service_software_options_details

        out["service_software_options"] = (
            capo_securityhub.types.aws_open_search_service_domain_service_software_options_details._deserialize_json(
                data["ServiceSoftwareOptions"]
            )
        )
    if data.get("ClusterConfig") is not None:
        import capo_securityhub.types.aws_open_search_service_domain_cluster_config_details

        out["cluster_config"] = (
            capo_securityhub.types.aws_open_search_service_domain_cluster_config_details._deserialize_json(
                data["ClusterConfig"]
            )
        )
    if data.get("DomainEndpointOptions") is not None:
        import capo_securityhub.types.aws_open_search_service_domain_domain_endpoint_options_details

        out["domain_endpoint_options"] = (
            capo_securityhub.types.aws_open_search_service_domain_domain_endpoint_options_details._deserialize_json(
                data["DomainEndpointOptions"]
            )
        )
    if data.get("VpcOptions") is not None:
        import capo_securityhub.types.aws_open_search_service_domain_vpc_options_details

        out["vpc_options"] = (
            capo_securityhub.types.aws_open_search_service_domain_vpc_options_details._deserialize_json(
                data["VpcOptions"]
            )
        )
    if data.get("LogPublishingOptions") is not None:
        import capo_securityhub.types.aws_open_search_service_domain_log_publishing_options_details

        out["log_publishing_options"] = (
            capo_securityhub.types.aws_open_search_service_domain_log_publishing_options_details._deserialize_json(
                data["LogPublishingOptions"]
            )
        )
    if data.get("DomainEndpoints") is not None:
        import capo_securityhub.types.field_map

        out["domain_endpoints"] = capo_securityhub.types.field_map._deserialize_json(
            data["DomainEndpoints"]
        )
    if data.get("AdvancedSecurityOptions") is not None:
        import capo_securityhub.types.aws_open_search_service_domain_advanced_security_options_details

        out["advanced_security_options"] = (
            capo_securityhub.types.aws_open_search_service_domain_advanced_security_options_details._deserialize_json(
                data["AdvancedSecurityOptions"]
            )
        )
    return out
