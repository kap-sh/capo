"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ManagedRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.amazon_resource_name
    import capo_cloudwatch.types.tag_list
    import capo_cloudwatch.types.template_name


class ManagedRule(TypedDict, closed=True):
    template_name: NotRequired["capo_cloudwatch.types.template_name.TemplateName"]
    """<p> The template name for the managed Contributor Insights rule, as returned by <code>ListManagedInsightRules</code>. </p>"""
    resource_arn: NotRequired[
        "capo_cloudwatch.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p> The ARN of an Amazon Web Services resource that has managed Contributor Insights rules. </p>"""
    tags: NotRequired["capo_cloudwatch.types.tag_list.TagList"]
    """<p> A list of key-value pairs that you can associate with a managed Contributor Insights rule. You can associate as many as 50 tags with a rule. Tags can help you organize and categorize your resources. You also can use them to scope user permissions by granting a user permission to access or change only the resources that have certain tag values. To associate tags with a rule, you must have the <code>cloudwatch:TagResource</code> permission in addition to the <code>cloudwatch:PutInsightRule</code> permission. If you are using this operation to update an existing Contributor Insights rule, any tags that you specify in this parameter are ignored. To change the tags of an existing rule, use <code>TagResource</code>. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ManagedRule) -> dict:
    out: dict = {}
    if "template_name" in value:
        out["TemplateName"] = value["template_name"]
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "tags" in value:
        import capo_cloudwatch.types.tag_list

        out["Tags"] = capo_cloudwatch.types.tag_list._serialize_aws_json_1_0(
            value["tags"]
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: ManagedRule, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "template_name" in value:
        pairs.append((f"{key_prefix}TemplateName", str(value["template_name"])))
    if "resource_arn" in value:
        pairs.append((f"{key_prefix}ResourceARN", str(value["resource_arn"])))
    if "tags" in value:
        import capo_cloudwatch.types.tag_list

        capo_cloudwatch.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ManagedRule) -> dict:
    out: dict = {}
    if "template_name" in value:
        out["TemplateName"] = value["template_name"]
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "tags" in value:
        import capo_cloudwatch.types.tag_list

        out["Tags"] = capo_cloudwatch.types.tag_list._serialize_cbor(value["tags"])
    return out
