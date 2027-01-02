"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#UpdateResourceSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__list_of_resource
    import capo_route53_recovery_readiness.types.__string_max64_pattern_aazaz09_z
    import capo_route53_recovery_readiness.types.__string_max256
    import capo_route53_recovery_readiness.types.__string_pattern_awsa_za_z09_a_za_z09
    import capo_route53_recovery_readiness.types.tags


class UpdateResourceSetResponse(TypedDict, closed=True):
    resource_set_arn: NotRequired[
        "capo_route53_recovery_readiness.types.__string_max256.__stringMax256"
    ]
    """<p>The Amazon Resource Name (ARN) for the resource set.</p>"""
    resource_set_name: NotRequired[
        "capo_route53_recovery_readiness.types.__string_max64_pattern_aazaz09_z.__stringMax64PatternAAZAZ09Z"
    ]
    """<p>The name of the resource set.</p>"""
    resource_set_type: NotRequired[
        "capo_route53_recovery_readiness.types.__string_pattern_awsa_za_z09_a_za_z09.__stringPatternAWSAZaZ09AZaZ09"
    ]
    """<p>The resource type of the resources in the resource set. Enter one of the following values for resource type:</p> <p>AWS::ApiGateway::Stage, AWS::ApiGatewayV2::Stage, AWS::AutoScaling::AutoScalingGroup, AWS::CloudWatch::Alarm, AWS::EC2::CustomerGateway, AWS::DynamoDB::Table, AWS::EC2::Volume, AWS::ElasticLoadBalancing::LoadBalancer, AWS::ElasticLoadBalancingV2::LoadBalancer, AWS::Lambda::Function, AWS::MSK::Cluster, AWS::RDS::DBCluster, AWS::Route53::HealthCheck, AWS::SQS::Queue, AWS::SNS::Topic, AWS::SNS::Subscription, AWS::EC2::VPC, AWS::EC2::VPNConnection, AWS::EC2::VPNGateway, AWS::Route53RecoveryReadiness::DNSTargetResource</p>"""
    resources: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of_resource.__listOfResource"
    ]
    """<p>A list of resource objects.</p>"""
    tags: NotRequired["capo_route53_recovery_readiness.types.tags.Tags"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateResourceSetResponse:
    out: UpdateResourceSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceSetArn") is not None:
        out["resource_set_arn"] = data["resourceSetArn"]
    if data.get("resourceSetName") is not None:
        out["resource_set_name"] = data["resourceSetName"]
    if data.get("resourceSetType") is not None:
        out["resource_set_type"] = data["resourceSetType"]
    if data.get("resources") is not None:
        import capo_route53_recovery_readiness.types.__list_of_resource

        out["resources"] = (
            capo_route53_recovery_readiness.types.__list_of_resource._deserialize_json(
                data["resources"]
            )
        )
    if data.get("tags") is not None:
        import capo_route53_recovery_readiness.types.tags

        out["tags"] = capo_route53_recovery_readiness.types.tags._deserialize_json(
            data["tags"]
        )
    return out
