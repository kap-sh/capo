"""Generated from Smithy shape ``com.amazonaws.networkfirewall#CreateFirewallRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.availability_zone_mappings
    import capo_network_firewall.types.boolean
    import capo_network_firewall.types.description
    import capo_network_firewall.types.enabled_analysis_types
    import capo_network_firewall.types.encryption_configuration
    import capo_network_firewall.types.igw_firewall_configuration
    import capo_network_firewall.types.nat_gateway_create_mappings_list
    import capo_network_firewall.types.proxy_settings
    import capo_network_firewall.types.resource_arn
    import capo_network_firewall.types.resource_name
    import capo_network_firewall.types.subnet_mappings
    import capo_network_firewall.types.tag_list
    import capo_network_firewall.types.transit_gateway_id
    import capo_network_firewall.types.transparent_filtering_nat_scope
    import capo_network_firewall.types.vpc_endpoint
    import capo_network_firewall.types.vpc_id


class CreateFirewallRequest(TypedDict, closed=True):
    firewall_name: "capo_network_firewall.types.resource_name.ResourceName"
    """<p>The descriptive name of the firewall. You can't change the name of a firewall after you create it.</p>"""
    firewall_policy_arn: "capo_network_firewall.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the <a>FirewallPolicy</a> that you want to use for the firewall.</p>"""
    vpc_id: NotRequired["capo_network_firewall.types.vpc_id.VpcId"]
    """<p>The unique identifier of the VPC where Network Firewall should create the firewall. </p> <p>You can't change this setting after you create the firewall. </p>"""
    subnet_mappings: NotRequired[
        "capo_network_firewall.types.subnet_mappings.SubnetMappings"
    ]
    """<p>The public subnets to use for your Network Firewall firewalls. Each subnet must belong to a different Availability Zone in the VPC. Network Firewall creates a firewall endpoint in each subnet. </p>"""
    delete_protection: NotRequired["capo_network_firewall.types.boolean.Boolean"]
    """<p>A flag indicating whether it is possible to delete the firewall. A setting of <code>TRUE</code> indicates that the firewall is protected against deletion. Use this setting to protect against accidentally deleting a firewall that is in use. When you create a firewall, the operation initializes this flag to <code>TRUE</code>.</p>"""
    subnet_change_protection: NotRequired["capo_network_firewall.types.boolean.Boolean"]
    """<p>A setting indicating whether the firewall is protected against changes to the subnet associations. Use this setting to protect against accidentally modifying the subnet associations for a firewall that is in use. When you create a firewall, the operation initializes this setting to <code>TRUE</code>.</p>"""
    firewall_policy_change_protection: NotRequired[
        "capo_network_firewall.types.boolean.Boolean"
    ]
    """<p>A setting indicating whether the firewall is protected against a change to the firewall policy association. Use this setting to protect against accidentally modifying the firewall policy for a firewall that is in use. When you create a firewall, the operation initializes this setting to <code>TRUE</code>.</p>"""
    description: NotRequired["capo_network_firewall.types.description.Description"]
    """<p>A description of the firewall.</p>"""
    tags: NotRequired["capo_network_firewall.types.tag_list.TagList"]
    """<p>The key:value pairs to associate with the resource.</p>"""
    encryption_configuration: NotRequired[
        "capo_network_firewall.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>A complex type that contains settings for encryption of your firewall resources.</p>"""
    enabled_analysis_types: NotRequired[
        "capo_network_firewall.types.enabled_analysis_types.EnabledAnalysisTypes"
    ]
    """<p>An optional setting indicating the specific traffic analysis types to enable on the firewall. </p>"""
    transit_gateway_id: NotRequired[
        "capo_network_firewall.types.transit_gateway_id.TransitGatewayId"
    ]
    """<p>Required when creating a transit gateway-attached firewall. The unique identifier of the transit gateway to attach to this firewall. You can provide either a transit gateway from your account or one that has been shared with you through Resource Access Manager.</p> <important> <p>After creating the firewall, you cannot change the transit gateway association. To use a different transit gateway, you must create a new firewall.</p> </important> <p>For information about creating firewalls, see <a>CreateFirewall</a>. For specific guidance about transit gateway-attached firewalls, see <a href="https://docs.aws.amazon.com/network-firewall/latest/developerguide/tgw-firewall-considerations.html">Considerations for transit gateway-attached firewalls</a> in the <i>Network Firewall Developer Guide</i>.</p>"""
    availability_zone_mappings: NotRequired[
        "capo_network_firewall.types.availability_zone_mappings.AvailabilityZoneMappings"
    ]
    """<p>Required. The Availability Zones where you want to create firewall endpoints for a transit gateway-attached firewall. You must specify at least one Availability Zone. Consider enabling the firewall in every Availability Zone where you have workloads to maintain Availability Zone isolation.</p> <p>You can modify Availability Zones later using <a>AssociateAvailabilityZones</a> or <a>DisassociateAvailabilityZones</a>, but this may briefly disrupt traffic. The <code>AvailabilityZoneChangeProtection</code> setting controls whether you can make these modifications.</p>"""
    availability_zone_change_protection: NotRequired[
        "capo_network_firewall.types.boolean.Boolean"
    ]
    """<p>Optional. A setting indicating whether the firewall is protected against changes to its Availability Zone configuration. When set to <code>TRUE</code>, you cannot add or remove Availability Zones without first disabling this protection using <a>UpdateAvailabilityZoneChangeProtection</a>.</p> <p>Default value: <code>FALSE</code> </p>"""
    igw_firewall_configuration: NotRequired[
        "capo_network_firewall.types.igw_firewall_configuration.IgwFirewallConfiguration"
    ]
    """<p>Settings that make this firewall an internet gateway firewall. An internet gateway firewall inspects all traffic between a VPC and its internet gateway, without changes to your subnets or route tables. Amazon Web Services Network Security Manager creates and manages internet gateway firewalls on your behalf, so you don't include this setting when you create a standard Network Firewall firewall.</p> <p>When this setting is present, <code>FirewallName</code> must equal the <code>VpcId</code>, <code>AvailabilityZoneMappings</code> is required and must use Availability Zone IDs, and you can't specify <code>SubnetMappings</code> or a transit gateway.</p>"""
    nat_gateway_create_mappings: NotRequired[
        "capo_network_firewall.types.nat_gateway_create_mappings_list.NatGatewayCreateMappingsList"
    ]
    """<p>The NAT gateways that Network Firewall creates for a proxy mode firewall, one for each Availability Zone. When you specify this, you create a proxy mode firewall. Destinations see the IP address of the NAT gateway in the client's Availability Zone as the source of the traffic.</p> <p>Specify one mapping for each Availability Zone in <code>VpcEndpoint</code>, and no other Availability Zones. Each NAT gateway subnet must be in the <code>VpcEndpoint</code> VPC and can't be one of the firewall endpoint subnets.</p> <p>You need permission to call the Amazon EC2 <code>CreateNatGateway</code> action.</p> <p>If Network Firewall can't set up an Availability Zone, for example because Amazon EC2 rejects the NAT gateway, it removes the Availability Zone from the firewall. It also deletes the NAT gateway that it created there. The Availability Zone's <code>Attachment</code> status is <code>FAILED</code>, and its status message explains why. You can add the Availability Zone again with <code>AssociateSubnets</code>. If no Availability Zone can be set up, the firewall status is <code>FAILED</code>.</p>"""
    proxy_settings: NotRequired[
        "capo_network_firewall.types.proxy_settings.ProxySettings"
    ]
    """<p>The proxy settings for a proxy mode firewall: the ports and protocols on which the firewall's proxy listens for traffic, and optionally your own domain name and certificate. If you don't specify listeners, the firewall listens for HTTP on port 3128 and HTTPS on port 8443.</p> <p>To change the listeners later, use <code>UpdateProxySettings</code>.</p>"""
    vpc_endpoint: NotRequired["capo_network_firewall.types.vpc_endpoint.VpcEndpoint"]
    """<p>The VPC and subnets for the endpoints of a proxy mode firewall. Network Firewall creates a firewall endpoint in each subnet that you specify. It also creates the firewall's NAT gateways in this VPC, in the subnets that you specify in <code>NatGatewayCreateMappings</code>.</p> <p>To create a proxy mode firewall, you must specify <code>VpcEndpoint</code> and <code>NatGatewayCreateMappings</code>, and you must not specify the top-level <code>VpcId</code> and <code>SubnetMappings</code>. Specify one subnet for each Availability Zone where you want to use the firewall.</p>"""
    transparent_filtering_nat_scope: NotRequired[
        "capo_network_firewall.types.transparent_filtering_nat_scope.TransparentFilteringNatScope"
    ]
    """<p>How a proxy mode firewall handles traffic that isn't sent to its proxy listener. If you don't specify a value, the firewall uses <code>NAT_ALL</code>. You can choose from the following values:</p> <ul> <li> <p> <code>NAT_ALL</code> - After inspection, the firewall sends this traffic out through its NAT gateway, which translates the source address.</p> </li> <li> <p> <code>NAT_NONE</code> - After inspection, the firewall returns this traffic to the firewall endpoint without address translation.</p> </li> </ul> <p>You can specify this only for a proxy mode firewall, and you can't change it after you create the firewall.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreateFirewallRequest) -> dict:
    out: dict = {}
    out["FirewallName"] = value["firewall_name"]
    out["FirewallPolicyArn"] = value["firewall_policy_arn"]
    if "vpc_id" in value:
        out["VpcId"] = value["vpc_id"]
    if "subnet_mappings" in value:
        import capo_network_firewall.types.subnet_mappings

        out["SubnetMappings"] = (
            capo_network_firewall.types.subnet_mappings.serialize_aws_json_1_0(
                value["subnet_mappings"]
            )
        )
    if "delete_protection" in value:
        out["DeleteProtection"] = value["delete_protection"]
    if "subnet_change_protection" in value:
        out["SubnetChangeProtection"] = value["subnet_change_protection"]
    if "firewall_policy_change_protection" in value:
        out["FirewallPolicyChangeProtection"] = value[
            "firewall_policy_change_protection"
        ]
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_network_firewall.types.tag_list

        out["Tags"] = capo_network_firewall.types.tag_list.serialize_aws_json_1_0(
            value["tags"]
        )
    if "encryption_configuration" in value:
        import capo_network_firewall.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_network_firewall.types.encryption_configuration.serialize_aws_json_1_0(
                value["encryption_configuration"]
            )
        )
    if "enabled_analysis_types" in value:
        import capo_network_firewall.types.enabled_analysis_types

        out["EnabledAnalysisTypes"] = (
            capo_network_firewall.types.enabled_analysis_types.serialize_aws_json_1_0(
                value["enabled_analysis_types"]
            )
        )
    if "transit_gateway_id" in value:
        out["TransitGatewayId"] = value["transit_gateway_id"]
    if "availability_zone_mappings" in value:
        import capo_network_firewall.types.availability_zone_mappings

        out["AvailabilityZoneMappings"] = (
            capo_network_firewall.types.availability_zone_mappings.serialize_aws_json_1_0(
                value["availability_zone_mappings"]
            )
        )
    if "availability_zone_change_protection" in value:
        out["AvailabilityZoneChangeProtection"] = value[
            "availability_zone_change_protection"
        ]
    if "igw_firewall_configuration" in value:
        import capo_network_firewall.types.igw_firewall_configuration

        out["IgwFirewallConfiguration"] = (
            capo_network_firewall.types.igw_firewall_configuration.serialize_aws_json_1_0(
                value["igw_firewall_configuration"]
            )
        )
    if "nat_gateway_create_mappings" in value:
        import capo_network_firewall.types.nat_gateway_create_mappings_list

        out["NatGatewayCreateMappings"] = (
            capo_network_firewall.types.nat_gateway_create_mappings_list.serialize_aws_json_1_0(
                value["nat_gateway_create_mappings"]
            )
        )
    if "proxy_settings" in value:
        import capo_network_firewall.types.proxy_settings

        out["ProxySettings"] = (
            capo_network_firewall.types.proxy_settings.serialize_aws_json_1_0(
                value["proxy_settings"]
            )
        )
    if "vpc_endpoint" in value:
        import capo_network_firewall.types.vpc_endpoint

        out["VpcEndpoint"] = (
            capo_network_firewall.types.vpc_endpoint.serialize_aws_json_1_0(
                value["vpc_endpoint"]
            )
        )
    if "transparent_filtering_nat_scope" in value:
        import capo_network_firewall.types.transparent_filtering_nat_scope

        out["TransparentFilteringNatScope"] = (
            capo_network_firewall.types.transparent_filtering_nat_scope.serialize_aws_json_1_0(
                value["transparent_filtering_nat_scope"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> CreateFirewallRequest:
    out: CreateFirewallRequest = {}  # type: ignore[typeddict-item]
    if data.get("FirewallName") is not None:
        out["firewall_name"] = data["FirewallName"]
    else:
        out["firewall_name"] = ""
    if data.get("FirewallPolicyArn") is not None:
        out["firewall_policy_arn"] = data["FirewallPolicyArn"]
    else:
        out["firewall_policy_arn"] = ""
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("SubnetMappings") is not None:
        import capo_network_firewall.types.subnet_mappings

        out["subnet_mappings"] = (
            capo_network_firewall.types.subnet_mappings.deserialize_aws_json_1_0(
                data["SubnetMappings"]
            )
        )
    if data.get("DeleteProtection") is not None:
        out["delete_protection"] = data["DeleteProtection"]
    if data.get("SubnetChangeProtection") is not None:
        out["subnet_change_protection"] = data["SubnetChangeProtection"]
    if data.get("FirewallPolicyChangeProtection") is not None:
        out["firewall_policy_change_protection"] = data[
            "FirewallPolicyChangeProtection"
        ]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Tags") is not None:
        import capo_network_firewall.types.tag_list

        out["tags"] = capo_network_firewall.types.tag_list.deserialize_aws_json_1_0(
            data["Tags"]
        )
    if data.get("EncryptionConfiguration") is not None:
        import capo_network_firewall.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_network_firewall.types.encryption_configuration.deserialize_aws_json_1_0(
                data["EncryptionConfiguration"]
            )
        )
    if data.get("EnabledAnalysisTypes") is not None:
        import capo_network_firewall.types.enabled_analysis_types

        out["enabled_analysis_types"] = (
            capo_network_firewall.types.enabled_analysis_types.deserialize_aws_json_1_0(
                data["EnabledAnalysisTypes"]
            )
        )
    if data.get("TransitGatewayId") is not None:
        out["transit_gateway_id"] = data["TransitGatewayId"]
    if data.get("AvailabilityZoneMappings") is not None:
        import capo_network_firewall.types.availability_zone_mappings

        out["availability_zone_mappings"] = (
            capo_network_firewall.types.availability_zone_mappings.deserialize_aws_json_1_0(
                data["AvailabilityZoneMappings"]
            )
        )
    if data.get("AvailabilityZoneChangeProtection") is not None:
        out["availability_zone_change_protection"] = data[
            "AvailabilityZoneChangeProtection"
        ]
    if data.get("IgwFirewallConfiguration") is not None:
        import capo_network_firewall.types.igw_firewall_configuration

        out["igw_firewall_configuration"] = (
            capo_network_firewall.types.igw_firewall_configuration.deserialize_aws_json_1_0(
                data["IgwFirewallConfiguration"]
            )
        )
    if data.get("NatGatewayCreateMappings") is not None:
        import capo_network_firewall.types.nat_gateway_create_mappings_list

        out["nat_gateway_create_mappings"] = (
            capo_network_firewall.types.nat_gateway_create_mappings_list.deserialize_aws_json_1_0(
                data["NatGatewayCreateMappings"]
            )
        )
    if data.get("ProxySettings") is not None:
        import capo_network_firewall.types.proxy_settings

        out["proxy_settings"] = (
            capo_network_firewall.types.proxy_settings.deserialize_aws_json_1_0(
                data["ProxySettings"]
            )
        )
    if data.get("VpcEndpoint") is not None:
        import capo_network_firewall.types.vpc_endpoint

        out["vpc_endpoint"] = (
            capo_network_firewall.types.vpc_endpoint.deserialize_aws_json_1_0(
                data["VpcEndpoint"]
            )
        )
    if data.get("TransparentFilteringNatScope") is not None:
        import capo_network_firewall.types.transparent_filtering_nat_scope

        out["transparent_filtering_nat_scope"] = (
            capo_network_firewall.types.transparent_filtering_nat_scope.deserialize_aws_json_1_0(
                data["TransparentFilteringNatScope"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateFirewallRequest) -> dict:
    out: dict = {}
    out["FirewallName"] = value["firewall_name"]
    out["FirewallPolicyArn"] = value["firewall_policy_arn"]
    if "vpc_id" in value:
        out["VpcId"] = value["vpc_id"]
    if "subnet_mappings" in value:
        import capo_network_firewall.types.subnet_mappings

        out["SubnetMappings"] = (
            capo_network_firewall.types.subnet_mappings.serialize_cbor(
                value["subnet_mappings"]
            )
        )
    if "delete_protection" in value:
        out["DeleteProtection"] = value["delete_protection"]
    if "subnet_change_protection" in value:
        out["SubnetChangeProtection"] = value["subnet_change_protection"]
    if "firewall_policy_change_protection" in value:
        out["FirewallPolicyChangeProtection"] = value[
            "firewall_policy_change_protection"
        ]
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_network_firewall.types.tag_list

        out["Tags"] = capo_network_firewall.types.tag_list.serialize_cbor(value["tags"])
    if "encryption_configuration" in value:
        import capo_network_firewall.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_network_firewall.types.encryption_configuration.serialize_cbor(
                value["encryption_configuration"]
            )
        )
    if "enabled_analysis_types" in value:
        import capo_network_firewall.types.enabled_analysis_types

        out["EnabledAnalysisTypes"] = (
            capo_network_firewall.types.enabled_analysis_types.serialize_cbor(
                value["enabled_analysis_types"]
            )
        )
    if "transit_gateway_id" in value:
        out["TransitGatewayId"] = value["transit_gateway_id"]
    if "availability_zone_mappings" in value:
        import capo_network_firewall.types.availability_zone_mappings

        out["AvailabilityZoneMappings"] = (
            capo_network_firewall.types.availability_zone_mappings.serialize_cbor(
                value["availability_zone_mappings"]
            )
        )
    if "availability_zone_change_protection" in value:
        out["AvailabilityZoneChangeProtection"] = value[
            "availability_zone_change_protection"
        ]
    if "igw_firewall_configuration" in value:
        import capo_network_firewall.types.igw_firewall_configuration

        out["IgwFirewallConfiguration"] = (
            capo_network_firewall.types.igw_firewall_configuration.serialize_cbor(
                value["igw_firewall_configuration"]
            )
        )
    if "nat_gateway_create_mappings" in value:
        import capo_network_firewall.types.nat_gateway_create_mappings_list

        out["NatGatewayCreateMappings"] = (
            capo_network_firewall.types.nat_gateway_create_mappings_list.serialize_cbor(
                value["nat_gateway_create_mappings"]
            )
        )
    if "proxy_settings" in value:
        import capo_network_firewall.types.proxy_settings

        out["ProxySettings"] = (
            capo_network_firewall.types.proxy_settings.serialize_cbor(
                value["proxy_settings"]
            )
        )
    if "vpc_endpoint" in value:
        import capo_network_firewall.types.vpc_endpoint

        out["VpcEndpoint"] = capo_network_firewall.types.vpc_endpoint.serialize_cbor(
            value["vpc_endpoint"]
        )
    if "transparent_filtering_nat_scope" in value:
        import capo_network_firewall.types.transparent_filtering_nat_scope

        out["TransparentFilteringNatScope"] = (
            capo_network_firewall.types.transparent_filtering_nat_scope.serialize_cbor(
                value["transparent_filtering_nat_scope"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> CreateFirewallRequest:
    out: CreateFirewallRequest = {}  # type: ignore[typeddict-item]
    if data.get("FirewallName") is not None:
        out["firewall_name"] = data["FirewallName"]
    else:
        out["firewall_name"] = ""
    if data.get("FirewallPolicyArn") is not None:
        out["firewall_policy_arn"] = data["FirewallPolicyArn"]
    else:
        out["firewall_policy_arn"] = ""
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("SubnetMappings") is not None:
        import capo_network_firewall.types.subnet_mappings

        out["subnet_mappings"] = (
            capo_network_firewall.types.subnet_mappings.deserialize_cbor(
                data["SubnetMappings"]
            )
        )
    if data.get("DeleteProtection") is not None:
        out["delete_protection"] = data["DeleteProtection"]
    if data.get("SubnetChangeProtection") is not None:
        out["subnet_change_protection"] = data["SubnetChangeProtection"]
    if data.get("FirewallPolicyChangeProtection") is not None:
        out["firewall_policy_change_protection"] = data[
            "FirewallPolicyChangeProtection"
        ]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Tags") is not None:
        import capo_network_firewall.types.tag_list

        out["tags"] = capo_network_firewall.types.tag_list.deserialize_cbor(
            data["Tags"]
        )
    if data.get("EncryptionConfiguration") is not None:
        import capo_network_firewall.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_network_firewall.types.encryption_configuration.deserialize_cbor(
                data["EncryptionConfiguration"]
            )
        )
    if data.get("EnabledAnalysisTypes") is not None:
        import capo_network_firewall.types.enabled_analysis_types

        out["enabled_analysis_types"] = (
            capo_network_firewall.types.enabled_analysis_types.deserialize_cbor(
                data["EnabledAnalysisTypes"]
            )
        )
    if data.get("TransitGatewayId") is not None:
        out["transit_gateway_id"] = data["TransitGatewayId"]
    if data.get("AvailabilityZoneMappings") is not None:
        import capo_network_firewall.types.availability_zone_mappings

        out["availability_zone_mappings"] = (
            capo_network_firewall.types.availability_zone_mappings.deserialize_cbor(
                data["AvailabilityZoneMappings"]
            )
        )
    if data.get("AvailabilityZoneChangeProtection") is not None:
        out["availability_zone_change_protection"] = data[
            "AvailabilityZoneChangeProtection"
        ]
    if data.get("IgwFirewallConfiguration") is not None:
        import capo_network_firewall.types.igw_firewall_configuration

        out["igw_firewall_configuration"] = (
            capo_network_firewall.types.igw_firewall_configuration.deserialize_cbor(
                data["IgwFirewallConfiguration"]
            )
        )
    if data.get("NatGatewayCreateMappings") is not None:
        import capo_network_firewall.types.nat_gateway_create_mappings_list

        out["nat_gateway_create_mappings"] = (
            capo_network_firewall.types.nat_gateway_create_mappings_list.deserialize_cbor(
                data["NatGatewayCreateMappings"]
            )
        )
    if data.get("ProxySettings") is not None:
        import capo_network_firewall.types.proxy_settings

        out["proxy_settings"] = (
            capo_network_firewall.types.proxy_settings.deserialize_cbor(
                data["ProxySettings"]
            )
        )
    if data.get("VpcEndpoint") is not None:
        import capo_network_firewall.types.vpc_endpoint

        out["vpc_endpoint"] = capo_network_firewall.types.vpc_endpoint.deserialize_cbor(
            data["VpcEndpoint"]
        )
    if data.get("TransparentFilteringNatScope") is not None:
        import capo_network_firewall.types.transparent_filtering_nat_scope

        out["transparent_filtering_nat_scope"] = (
            capo_network_firewall.types.transparent_filtering_nat_scope.deserialize_cbor(
                data["TransparentFilteringNatScope"]
            )
        )
    return out
