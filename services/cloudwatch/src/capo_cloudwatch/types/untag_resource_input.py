"""Generated from Smithy shape ``com.amazonaws.cloudwatch#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.amazon_resource_name
    import capo_cloudwatch.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: NotRequired[
        "capo_cloudwatch.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The ARN of the CloudWatch resource that you're removing tags from.</p> <p>The ARN format of an alarm is <code>arn:aws:cloudwatch:<i>Region</i>:<i>account-id</i>:alarm:<i>alarm-name</i> </code> </p> <p>The ARN format of a Contributor Insights rule is <code>arn:aws:cloudwatch:<i>Region</i>:<i>account-id</i>:insight-rule/<i>insight-rule-name</i> </code> </p> <p>The ARN format of a dashboard is <code>arn:aws:cloudwatch::<i>account-id</i>:dashboard/<i>dashboard-name</i> </code> </p> <p>The ARN format of a metric stream is <code>arn:aws:cloudwatch:<i>Region</i>:<i>account-id</i>:metric-stream/<i>metric-stream-name</i> </code> </p> <p>For more information about ARN format, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazoncloudwatch.html#amazoncloudwatch-resources-for-iam-policies"> Resource Types Defined by Amazon CloudWatch</a> in the <i>Amazon Web Services General Reference</i>.</p>"""
    tag_keys: NotRequired["capo_cloudwatch.types.tag_key_list.TagKeyList"]
    """<p>The list of tag keys to remove from the resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagResourceInput) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "tag_keys" in value:
        import capo_cloudwatch.types.tag_key_list

        out["TagKeys"] = capo_cloudwatch.types.tag_key_list._serialize_aws_json_1_0(
            value["tag_keys"]
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: UntagResourceInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_arn" in value:
        pairs.append((f"{key_prefix}ResourceARN", str(value["resource_arn"])))
    if "tag_keys" in value:
        import capo_cloudwatch.types.tag_key_list

        capo_cloudwatch.types.tag_key_list._serialize_query(
            value["tag_keys"], pairs, f"{key_prefix}TagKeys"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourceInput) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "tag_keys" in value:
        import capo_cloudwatch.types.tag_key_list

        out["TagKeys"] = capo_cloudwatch.types.tag_key_list._serialize_cbor(
            value["tag_keys"]
        )
    return out
