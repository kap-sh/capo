"""Generated from Smithy shape ``com.amazonaws.rds#Branch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.boolean_optional
    import capo_rds.types.branch_name
    import capo_rds.types.branch_scaling_configuration
    import capo_rds.types.branch_status
    import capo_rds.types.integer_optional
    import capo_rds.types.long_optional
    import capo_rds.types.string
    import capo_rds.types.t_stamp
    import capo_rds.types.tag_list
    import capo_rds.types.vpc_security_group_membership_list


class Branch(TypedDict, closed=True):
    branch_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the branch.</p>"""
    branch_create_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time when the branch was created, in Universal Coordinated Time (UTC).</p>"""
    branch_expiry_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time when the branch expires, in Universal Coordinated Time (UTC). Amazon RDS deletes the branch at this time.</p>"""
    branch_name: NotRequired["capo_rds.types.branch_name.BranchName"]
    """<p>The name of the branch.</p>"""
    branch_resource_id: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Web Services Region-unique, immutable identifier of the branch.</p>"""
    db_cluster_parameter_group: NotRequired["capo_rds.types.string.String"]
    """<p>The name of the DB cluster parameter group of the branch.</p>"""
    db_subnet_group: NotRequired["capo_rds.types.string.String"]
    """<p>The name of the DB subnet group of the branch.</p>"""
    endpoint: NotRequired["capo_rds.types.string.String"]
    """<p>The DNS address of the branch. Connect to the branch at this address.</p>"""
    engine: NotRequired["capo_rds.types.string.String"]
    """<p>The database engine of the branch.</p>"""
    engine_version: NotRequired["capo_rds.types.string.String"]
    """<p>The version of the database engine of the branch.</p>"""
    http_endpoint_enabled: NotRequired[
        "capo_rds.types.boolean_optional.BooleanOptional"
    ]
    """<p>Indicates whether you can use the RDS Data API through the HTTP endpoint of the branch.</p>"""
    iam_database_authentication_enabled: NotRequired[
        "capo_rds.types.boolean_optional.BooleanOptional"
    ]
    """<p>Indicates whether mapping of Amazon Web Services Identity and Access Management (IAM) accounts to database accounts is enabled for the branch.</p>"""
    internet_access_gateway_enabled: NotRequired[
        "capo_rds.types.boolean_optional.BooleanOptional"
    ]
    """<p>Indicates whether the branch has internet-based connectivity enabled through an internet access gateway. With an internet access gateway, you connect to the branch over the internet without a VPC.</p>"""
    port: NotRequired["capo_rds.types.integer_optional.IntegerOptional"]
    """<p>The port that the branch listens on.</p>"""
    root_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the root DB cluster of the branch.</p>"""
    scaling_configuration: NotRequired[
        "capo_rds.types.branch_scaling_configuration.BranchScalingConfiguration"
    ]
    """<p>The capacity settings of the branch.</p>"""
    source_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the source of the branch: the root DB cluster, or the branch that the branch was created from.</p>"""
    status: NotRequired["capo_rds.types.branch_status.BranchStatus"]
    """<p>The status of the branch.</p> <p>The branch status can be one of the following values:</p> <dl> <dt>creating</dt> <dd> <p>The branch is being created.</p> </dd> <dt>available</dt> <dd> <p>The branch is ready for use.</p> </dd> <dt>deleting</dt> <dd> <p>The branch is being deleted.</p> </dd> <dt>failed</dt> <dd> <p>The branch couldn't be created.</p> </dd> <dt>insufficient-capacity</dt> <dd> <p>The branch couldn't be created because there wasn't enough capacity. Delete the branch and try again later.</p> </dd> <dt>incompatible-network</dt> <dd> <p>The branch couldn't be created because of the network configuration of the source DB cluster.</p> </dd> </dl>"""
    tag_list: NotRequired["capo_rds.types.tag_list.TagList"]
    """<p>The tags assigned to the branch.</p>"""
    ttl_seconds: NotRequired["capo_rds.types.long_optional.LongOptional"]
    """<p>The time to live (TTL) of the branch, in seconds after the branch was created.</p>"""
    vpc_security_groups: NotRequired[
        "capo_rds.types.vpc_security_group_membership_list.VpcSecurityGroupMembershipList"
    ]
    """<p>The VPC security groups of the branch.</p>"""


# --- awsQuery ser/de ---
def serialize_query(value: Branch, pairs: list[tuple[str, str]], prefix: str) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "branch_arn" in value:
        pairs.append((f"{key_prefix}BranchArn", str(value["branch_arn"])))
    if "branch_create_time" in value:
        import capo_rds.types.t_stamp

        capo_rds.types.t_stamp.serialize_query(
            value["branch_create_time"], pairs, f"{key_prefix}BranchCreateTime"
        )
    if "branch_expiry_time" in value:
        import capo_rds.types.t_stamp

        capo_rds.types.t_stamp.serialize_query(
            value["branch_expiry_time"], pairs, f"{key_prefix}BranchExpiryTime"
        )
    if "branch_name" in value:
        pairs.append((f"{key_prefix}BranchName", str(value["branch_name"])))
    if "branch_resource_id" in value:
        pairs.append(
            (f"{key_prefix}BranchResourceId", str(value["branch_resource_id"]))
        )
    if "db_cluster_parameter_group" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterParameterGroup",
                str(value["db_cluster_parameter_group"]),
            )
        )
    if "db_subnet_group" in value:
        pairs.append((f"{key_prefix}DBSubnetGroup", str(value["db_subnet_group"])))
    if "endpoint" in value:
        pairs.append((f"{key_prefix}Endpoint", str(value["endpoint"])))
    if "engine" in value:
        pairs.append((f"{key_prefix}Engine", str(value["engine"])))
    if "engine_version" in value:
        pairs.append((f"{key_prefix}EngineVersion", str(value["engine_version"])))
    if "http_endpoint_enabled" in value:
        pairs.append(
            (
                f"{key_prefix}HttpEndpointEnabled",
                "true" if value["http_endpoint_enabled"] else "false",
            )
        )
    if "iam_database_authentication_enabled" in value:
        pairs.append(
            (
                f"{key_prefix}IAMDatabaseAuthenticationEnabled",
                "true" if value["iam_database_authentication_enabled"] else "false",
            )
        )
    if "internet_access_gateway_enabled" in value:
        pairs.append(
            (
                f"{key_prefix}InternetAccessGatewayEnabled",
                "true" if value["internet_access_gateway_enabled"] else "false",
            )
        )
    if "port" in value:
        pairs.append((f"{key_prefix}Port", str(value["port"])))
    if "root_arn" in value:
        pairs.append((f"{key_prefix}RootArn", str(value["root_arn"])))
    if "scaling_configuration" in value:
        import capo_rds.types.branch_scaling_configuration

        capo_rds.types.branch_scaling_configuration.serialize_query(
            value["scaling_configuration"], pairs, f"{key_prefix}ScalingConfiguration"
        )
    if "source_arn" in value:
        pairs.append((f"{key_prefix}SourceArn", str(value["source_arn"])))
    if "status" in value:
        import capo_rds.types.branch_status

        capo_rds.types.branch_status.serialize_query(
            value["status"], pairs, f"{key_prefix}Status"
        )
    if "tag_list" in value:
        import capo_rds.types.tag_list

        capo_rds.types.tag_list.serialize_query(
            value["tag_list"], pairs, f"{key_prefix}TagList"
        )
    if "ttl_seconds" in value:
        pairs.append((f"{key_prefix}TtlSeconds", str(value["ttl_seconds"])))
    if "vpc_security_groups" in value:
        import capo_rds.types.vpc_security_group_membership_list

        capo_rds.types.vpc_security_group_membership_list.serialize_query(
            value["vpc_security_groups"], pairs, f"{key_prefix}VpcSecurityGroups"
        )


def deserialize_query(el: Element) -> Branch:
    out: Branch = {}  # type: ignore[typeddict-item]
    child_branch_arn = el.find("BranchArn")
    if child_branch_arn is not None:
        out["branch_arn"] = str(child_branch_arn.text or "")
    child_branch_create_time = el.find("BranchCreateTime")
    if child_branch_create_time is not None:
        import capo_rds.types.t_stamp

        out["branch_create_time"] = capo_rds.types.t_stamp.deserialize_query(
            child_branch_create_time
        )
    child_branch_expiry_time = el.find("BranchExpiryTime")
    if child_branch_expiry_time is not None:
        import capo_rds.types.t_stamp

        out["branch_expiry_time"] = capo_rds.types.t_stamp.deserialize_query(
            child_branch_expiry_time
        )
    child_branch_name = el.find("BranchName")
    if child_branch_name is not None:
        out["branch_name"] = str(child_branch_name.text or "")
    child_branch_resource_id = el.find("BranchResourceId")
    if child_branch_resource_id is not None:
        out["branch_resource_id"] = str(child_branch_resource_id.text or "")
    child_db_cluster_parameter_group = el.find("DBClusterParameterGroup")
    if child_db_cluster_parameter_group is not None:
        out["db_cluster_parameter_group"] = str(
            child_db_cluster_parameter_group.text or ""
        )
    child_db_subnet_group = el.find("DBSubnetGroup")
    if child_db_subnet_group is not None:
        out["db_subnet_group"] = str(child_db_subnet_group.text or "")
    child_endpoint = el.find("Endpoint")
    if child_endpoint is not None:
        out["endpoint"] = str(child_endpoint.text or "")
    child_engine = el.find("Engine")
    if child_engine is not None:
        out["engine"] = str(child_engine.text or "")
    child_engine_version = el.find("EngineVersion")
    if child_engine_version is not None:
        out["engine_version"] = str(child_engine_version.text or "")
    child_http_endpoint_enabled = el.find("HttpEndpointEnabled")
    if child_http_endpoint_enabled is not None:
        out["http_endpoint_enabled"] = (
            child_http_endpoint_enabled.text or ""
        ).lower() == "true"
    child_iam_database_authentication_enabled = el.find(
        "IAMDatabaseAuthenticationEnabled"
    )
    if child_iam_database_authentication_enabled is not None:
        out["iam_database_authentication_enabled"] = (
            child_iam_database_authentication_enabled.text or ""
        ).lower() == "true"
    child_internet_access_gateway_enabled = el.find("InternetAccessGatewayEnabled")
    if child_internet_access_gateway_enabled is not None:
        out["internet_access_gateway_enabled"] = (
            child_internet_access_gateway_enabled.text or ""
        ).lower() == "true"
    child_port = el.find("Port")
    if child_port is not None:
        out["port"] = int(child_port.text or "")
    child_root_arn = el.find("RootArn")
    if child_root_arn is not None:
        out["root_arn"] = str(child_root_arn.text or "")
    child_scaling_configuration = el.find("ScalingConfiguration")
    if child_scaling_configuration is not None:
        import capo_rds.types.branch_scaling_configuration

        out["scaling_configuration"] = (
            capo_rds.types.branch_scaling_configuration.deserialize_query(
                child_scaling_configuration
            )
        )
    child_source_arn = el.find("SourceArn")
    if child_source_arn is not None:
        out["source_arn"] = str(child_source_arn.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        import capo_rds.types.branch_status

        out["status"] = capo_rds.types.branch_status.deserialize_query(child_status)
    child_tag_list = el.find("TagList")
    if child_tag_list is not None:
        import capo_rds.types.tag_list

        out["tag_list"] = capo_rds.types.tag_list.deserialize_query(child_tag_list)
    child_ttl_seconds = el.find("TtlSeconds")
    if child_ttl_seconds is not None:
        out["ttl_seconds"] = int(child_ttl_seconds.text or "")
    child_vpc_security_groups = el.find("VpcSecurityGroups")
    if child_vpc_security_groups is not None:
        import capo_rds.types.vpc_security_group_membership_list

        out["vpc_security_groups"] = (
            capo_rds.types.vpc_security_group_membership_list.deserialize_query(
                child_vpc_security_groups
            )
        )
    return out
