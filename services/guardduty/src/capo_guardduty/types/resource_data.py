"""Generated from Smithy shape ``com.amazonaws.guardduty#ResourceData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.access_key
    import capo_guardduty.types.autoscaling_auto_scaling_group
    import capo_guardduty.types.bedrock_guardrail_resource
    import capo_guardduty.types.cloudformation_stack
    import capo_guardduty.types.container_finding_resource
    import capo_guardduty.types.ec2_image
    import capo_guardduty.types.ec2_instance
    import capo_guardduty.types.ec2_launch_template
    import capo_guardduty.types.ec2_network_interface
    import capo_guardduty.types.ec2_vpc
    import capo_guardduty.types.ecs_cluster
    import capo_guardduty.types.ecs_task
    import capo_guardduty.types.eks_cluster
    import capo_guardduty.types.iam_instance_profile_v2
    import capo_guardduty.types.kubernetes_workload
    import capo_guardduty.types.s3_bucket
    import capo_guardduty.types.s3_object


class ResourceData(TypedDict, closed=True):
    s3_bucket: NotRequired["capo_guardduty.types.s3_bucket.S3Bucket"]
    """<p>Contains information about the Amazon S3 bucket.</p>"""
    ec2_instance: NotRequired["capo_guardduty.types.ec2_instance.Ec2Instance"]
    """<p>Contains information about the Amazon EC2 instance.</p>"""
    access_key: NotRequired["capo_guardduty.types.access_key.AccessKey"]
    """<p>Contains information about the IAM access key details of a user that involved in the GuardDuty finding.</p>"""
    ec2_network_interface: NotRequired[
        "capo_guardduty.types.ec2_network_interface.Ec2NetworkInterface"
    ]
    """<p>Contains information about the elastic network interface of the Amazon EC2 instance.</p>"""
    s3_object: NotRequired["capo_guardduty.types.s3_object.S3Object"]
    """<p>Contains information about the Amazon S3 object.</p>"""
    eks_cluster: NotRequired["capo_guardduty.types.eks_cluster.EksCluster"]
    """<p>Contains detailed information about the Amazon EKS cluster associated with the activity that prompted GuardDuty to generate a finding.</p>"""
    kubernetes_workload: NotRequired[
        "capo_guardduty.types.kubernetes_workload.KubernetesWorkload"
    ]
    """<p>Contains detailed information about the Kubernetes workload associated with the activity that prompted GuardDuty to generate a finding.</p>"""
    container: NotRequired[
        "capo_guardduty.types.container_finding_resource.ContainerFindingResource"
    ]
    """<p>Contains detailed information about the container associated with the activity that prompted GuardDuty to generate a finding.</p>"""
    ecs_cluster: NotRequired["capo_guardduty.types.ecs_cluster.EcsCluster"]
    """<p>Contains detailed information about the Amazon ECS cluster associated with the activity that prompted GuardDuty to generate a finding.</p>"""
    ecs_task: NotRequired["capo_guardduty.types.ecs_task.EcsTask"]
    """<p>Contains detailed information about the Amazon ECS task associated with the activity that prompted GuardDuty to generate a finding.</p>"""
    iam_instance_profile: NotRequired[
        "capo_guardduty.types.iam_instance_profile_v2.IamInstanceProfileV2"
    ]
    """<p>Contains detailed information about the IAM instance profile associated with the activity that prompted GuardDuty to generate a finding.</p>"""
    autoscaling_auto_scaling_group: NotRequired[
        "capo_guardduty.types.autoscaling_auto_scaling_group.AutoscalingAutoScalingGroup"
    ]
    """<p>Contains detailed information about the Auto Scaling Group associated with the activity that prompted GuardDuty to generate a finding.</p>"""
    ec2_launch_template: NotRequired[
        "capo_guardduty.types.ec2_launch_template.Ec2LaunchTemplate"
    ]
    """<p>Contains detailed information about the EC2 launch template associated with the activity that prompted GuardDuty to generate a finding.</p>"""
    ec2_vpc: NotRequired["capo_guardduty.types.ec2_vpc.Ec2Vpc"]
    """<p>Contains detailed information about the EC2 VPC associated with the activity that prompted GuardDuty to generate a finding.</p>"""
    ec2_image: NotRequired["capo_guardduty.types.ec2_image.Ec2Image"]
    """<p>Contains detailed information about the EC2 Image associated with the activity that prompted GuardDuty to generate a finding.</p>"""
    cloudformation_stack: NotRequired[
        "capo_guardduty.types.cloudformation_stack.CloudformationStack"
    ]
    """<p>Contains detailed information about the CloudFormation stack associated with the activity that prompted GuardDuty to generate a finding.</p>"""
    bedrock_guardrail: NotRequired[
        "capo_guardduty.types.bedrock_guardrail_resource.BedrockGuardrailResource"
    ]
    """<p>Contains detailed information about the Amazon Bedrock guardrail associated with the activity that prompted GuardDuty to generate a finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceData:
    out: ResourceData = {}  # type: ignore[typeddict-item]
    if data.get("s3Bucket") is not None:
        import capo_guardduty.types.s3_bucket

        out["s3_bucket"] = capo_guardduty.types.s3_bucket._deserialize_json(
            data["s3Bucket"]
        )
    if data.get("ec2Instance") is not None:
        import capo_guardduty.types.ec2_instance

        out["ec2_instance"] = capo_guardduty.types.ec2_instance._deserialize_json(
            data["ec2Instance"]
        )
    if data.get("accessKey") is not None:
        import capo_guardduty.types.access_key

        out["access_key"] = capo_guardduty.types.access_key._deserialize_json(
            data["accessKey"]
        )
    if data.get("ec2NetworkInterface") is not None:
        import capo_guardduty.types.ec2_network_interface

        out["ec2_network_interface"] = (
            capo_guardduty.types.ec2_network_interface._deserialize_json(
                data["ec2NetworkInterface"]
            )
        )
    if data.get("s3Object") is not None:
        import capo_guardduty.types.s3_object

        out["s3_object"] = capo_guardduty.types.s3_object._deserialize_json(
            data["s3Object"]
        )
    if data.get("eksCluster") is not None:
        import capo_guardduty.types.eks_cluster

        out["eks_cluster"] = capo_guardduty.types.eks_cluster._deserialize_json(
            data["eksCluster"]
        )
    if data.get("kubernetesWorkload") is not None:
        import capo_guardduty.types.kubernetes_workload

        out["kubernetes_workload"] = (
            capo_guardduty.types.kubernetes_workload._deserialize_json(
                data["kubernetesWorkload"]
            )
        )
    if data.get("container") is not None:
        import capo_guardduty.types.container_finding_resource

        out["container"] = (
            capo_guardduty.types.container_finding_resource._deserialize_json(
                data["container"]
            )
        )
    if data.get("ecsCluster") is not None:
        import capo_guardduty.types.ecs_cluster

        out["ecs_cluster"] = capo_guardduty.types.ecs_cluster._deserialize_json(
            data["ecsCluster"]
        )
    if data.get("ecsTask") is not None:
        import capo_guardduty.types.ecs_task

        out["ecs_task"] = capo_guardduty.types.ecs_task._deserialize_json(
            data["ecsTask"]
        )
    if data.get("iamInstanceProfile") is not None:
        import capo_guardduty.types.iam_instance_profile_v2

        out["iam_instance_profile"] = (
            capo_guardduty.types.iam_instance_profile_v2._deserialize_json(
                data["iamInstanceProfile"]
            )
        )
    if data.get("autoscalingAutoScalingGroup") is not None:
        import capo_guardduty.types.autoscaling_auto_scaling_group

        out["autoscaling_auto_scaling_group"] = (
            capo_guardduty.types.autoscaling_auto_scaling_group._deserialize_json(
                data["autoscalingAutoScalingGroup"]
            )
        )
    if data.get("ec2LaunchTemplate") is not None:
        import capo_guardduty.types.ec2_launch_template

        out["ec2_launch_template"] = (
            capo_guardduty.types.ec2_launch_template._deserialize_json(
                data["ec2LaunchTemplate"]
            )
        )
    if data.get("ec2Vpc") is not None:
        import capo_guardduty.types.ec2_vpc

        out["ec2_vpc"] = capo_guardduty.types.ec2_vpc._deserialize_json(data["ec2Vpc"])
    if data.get("ec2Image") is not None:
        import capo_guardduty.types.ec2_image

        out["ec2_image"] = capo_guardduty.types.ec2_image._deserialize_json(
            data["ec2Image"]
        )
    if data.get("cloudformationStack") is not None:
        import capo_guardduty.types.cloudformation_stack

        out["cloudformation_stack"] = (
            capo_guardduty.types.cloudformation_stack._deserialize_json(
                data["cloudformationStack"]
            )
        )
    if data.get("bedrockGuardrail") is not None:
        import capo_guardduty.types.bedrock_guardrail_resource

        out["bedrock_guardrail"] = (
            capo_guardduty.types.bedrock_guardrail_resource._deserialize_json(
                data["bedrockGuardrail"]
            )
        )
    return out


def _redact_sensitive(value: ResourceData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "ec2_network_interface" in value:
        import capo_guardduty.types.ec2_network_interface

        out["ec2_network_interface"] = (
            capo_guardduty.types.ec2_network_interface._redact_sensitive(
                value["ec2_network_interface"]
            )
        )
    return out
