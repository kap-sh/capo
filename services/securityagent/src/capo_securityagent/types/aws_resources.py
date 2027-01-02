"""Generated from Smithy shape ``com.amazonaws.securityagent#AWSResources``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.iam_roles
    import capo_securityagent.types.lambda_function_arns
    import capo_securityagent.types.log_group_arns
    import capo_securityagent.types.s3_bucket_arns
    import capo_securityagent.types.secret_arns
    import capo_securityagent.types.vpc_configs


class AWSResources(TypedDict, closed=True):
    vpcs: NotRequired["capo_securityagent.types.vpc_configs.VpcConfigs"]
    """<p>The VPC configurations associated with the agent space.</p>"""
    log_groups: NotRequired["capo_securityagent.types.log_group_arns.LogGroupArns"]
    """<p>The Amazon Resource Names (ARNs) of the CloudWatch log groups associated with the agent space.</p>"""
    s3_buckets: NotRequired["capo_securityagent.types.s3_bucket_arns.S3BucketArns"]
    """<p>The Amazon Resource Names (ARNs) of the S3 buckets associated with the agent space.</p>"""
    secret_arns: NotRequired["capo_securityagent.types.secret_arns.SecretArns"]
    """<p>The Amazon Resource Names (ARNs) of the Secrets Manager secrets associated with the agent space.</p>"""
    lambda_function_arns: NotRequired[
        "capo_securityagent.types.lambda_function_arns.LambdaFunctionArns"
    ]
    """<p>The Amazon Resource Names (ARNs) of the Lambda functions associated with the agent space.</p>"""
    iam_roles: NotRequired["capo_securityagent.types.iam_roles.IamRoles"]
    """<p>The IAM roles associated with the agent space.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AWSResources) -> dict:
    out: dict = {}
    if "vpcs" in value:
        import capo_securityagent.types.vpc_configs

        out["vpcs"] = capo_securityagent.types.vpc_configs._serialize_json(
            value["vpcs"]
        )
    if "log_groups" in value:
        import capo_securityagent.types.log_group_arns

        out["logGroups"] = capo_securityagent.types.log_group_arns._serialize_json(
            value["log_groups"]
        )
    if "s3_buckets" in value:
        import capo_securityagent.types.s3_bucket_arns

        out["s3Buckets"] = capo_securityagent.types.s3_bucket_arns._serialize_json(
            value["s3_buckets"]
        )
    if "secret_arns" in value:
        import capo_securityagent.types.secret_arns

        out["secretArns"] = capo_securityagent.types.secret_arns._serialize_json(
            value["secret_arns"]
        )
    if "lambda_function_arns" in value:
        import capo_securityagent.types.lambda_function_arns

        out["lambdaFunctionArns"] = (
            capo_securityagent.types.lambda_function_arns._serialize_json(
                value["lambda_function_arns"]
            )
        )
    if "iam_roles" in value:
        import capo_securityagent.types.iam_roles

        out["iamRoles"] = capo_securityagent.types.iam_roles._serialize_json(
            value["iam_roles"]
        )
    return out


def _deserialize_json(data: dict) -> AWSResources:
    out: AWSResources = {}  # type: ignore[typeddict-item]
    if data.get("vpcs") is not None:
        import capo_securityagent.types.vpc_configs

        out["vpcs"] = capo_securityagent.types.vpc_configs._deserialize_json(
            data["vpcs"]
        )
    if data.get("logGroups") is not None:
        import capo_securityagent.types.log_group_arns

        out["log_groups"] = capo_securityagent.types.log_group_arns._deserialize_json(
            data["logGroups"]
        )
    if data.get("s3Buckets") is not None:
        import capo_securityagent.types.s3_bucket_arns

        out["s3_buckets"] = capo_securityagent.types.s3_bucket_arns._deserialize_json(
            data["s3Buckets"]
        )
    if data.get("secretArns") is not None:
        import capo_securityagent.types.secret_arns

        out["secret_arns"] = capo_securityagent.types.secret_arns._deserialize_json(
            data["secretArns"]
        )
    if data.get("lambdaFunctionArns") is not None:
        import capo_securityagent.types.lambda_function_arns

        out["lambda_function_arns"] = (
            capo_securityagent.types.lambda_function_arns._deserialize_json(
                data["lambdaFunctionArns"]
            )
        )
    if data.get("iamRoles") is not None:
        import capo_securityagent.types.iam_roles

        out["iam_roles"] = capo_securityagent.types.iam_roles._deserialize_json(
            data["iamRoles"]
        )
    return out
