"""Generated from Smithy shape ``com.amazonaws.inspector2#ResourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.aws_ec2_instance_details
    import capo_inspector2.types.aws_ecr_container_image_details
    import capo_inspector2.types.aws_lambda_function_details
    import capo_inspector2.types.code_repository_details
    import capo_inspector2.types.image
    import capo_inspector2.types.machine_image_details
    import capo_inspector2.types.serverless_function
    import capo_inspector2.types.vm


class ResourceDetails(TypedDict, closed=True):
    aws_ec2_instance: NotRequired[
        "capo_inspector2.types.aws_ec2_instance_details.AwsEc2InstanceDetails"
    ]
    """<p>An object that contains details about the Amazon EC2 instance involved in the finding.</p>"""
    aws_ecr_container_image: NotRequired[
        "capo_inspector2.types.aws_ecr_container_image_details.AwsEcrContainerImageDetails"
    ]
    """<p>An object that contains details about the Amazon ECR container image involved in the finding.</p>"""
    aws_lambda_function: NotRequired[
        "capo_inspector2.types.aws_lambda_function_details.AwsLambdaFunctionDetails"
    ]
    """<p>A summary of the information about an Amazon Web Services Lambda function affected by a finding.</p>"""
    code_repository: NotRequired[
        "capo_inspector2.types.code_repository_details.CodeRepositoryDetails"
    ]
    """<p>Contains details about a code repository resource associated with a finding.</p>"""
    machine_image: NotRequired[
        "capo_inspector2.types.machine_image_details.MachineImageDetails"
    ]
    """<p>An object that contains details about the Amazon Machine Image (AMI) involved in the finding.</p>"""
    vm: NotRequired["capo_inspector2.types.vm.Vm"]
    """<p>An object that contains details about a VM instance involved in the finding.</p>"""
    image: NotRequired["capo_inspector2.types.image.Image"]
    """<p>An object that contains details about a container image involved in the finding.</p>"""
    serverless_function: NotRequired[
        "capo_inspector2.types.serverless_function.ServerlessFunction"
    ]
    """<p>An object that contains details about a serverless function involved in the finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceDetails:
    out: ResourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("awsEc2Instance") is not None:
        import capo_inspector2.types.aws_ec2_instance_details

        out["aws_ec2_instance"] = (
            capo_inspector2.types.aws_ec2_instance_details._deserialize_json(
                data["awsEc2Instance"]
            )
        )
    if data.get("awsEcrContainerImage") is not None:
        import capo_inspector2.types.aws_ecr_container_image_details

        out["aws_ecr_container_image"] = (
            capo_inspector2.types.aws_ecr_container_image_details._deserialize_json(
                data["awsEcrContainerImage"]
            )
        )
    if data.get("awsLambdaFunction") is not None:
        import capo_inspector2.types.aws_lambda_function_details

        out["aws_lambda_function"] = (
            capo_inspector2.types.aws_lambda_function_details._deserialize_json(
                data["awsLambdaFunction"]
            )
        )
    if data.get("codeRepository") is not None:
        import capo_inspector2.types.code_repository_details

        out["code_repository"] = (
            capo_inspector2.types.code_repository_details._deserialize_json(
                data["codeRepository"]
            )
        )
    if data.get("machineImage") is not None:
        import capo_inspector2.types.machine_image_details

        out["machine_image"] = (
            capo_inspector2.types.machine_image_details._deserialize_json(
                data["machineImage"]
            )
        )
    if data.get("vm") is not None:
        import capo_inspector2.types.vm

        out["vm"] = capo_inspector2.types.vm._deserialize_json(data["vm"])
    if data.get("image") is not None:
        import capo_inspector2.types.image

        out["image"] = capo_inspector2.types.image._deserialize_json(data["image"])
    if data.get("serverlessFunction") is not None:
        import capo_inspector2.types.serverless_function

        out["serverless_function"] = (
            capo_inspector2.types.serverless_function._deserialize_json(
                data["serverlessFunction"]
            )
        )
    return out
