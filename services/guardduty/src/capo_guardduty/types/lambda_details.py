"""Generated from Smithy shape ``com.amazonaws.guardduty#LambdaDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string
    import capo_guardduty.types.tags
    import capo_guardduty.types.timestamp
    import capo_guardduty.types.vpc_config


class LambdaDetails(TypedDict, closed=True):
    function_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>Amazon Resource Name (ARN) of the Lambda function.</p>"""
    function_name: NotRequired["capo_guardduty.types.string.String"]
    """<p>Name of the Lambda function.</p>"""
    description: NotRequired["capo_guardduty.types.string.String"]
    """<p>Description of the Lambda function.</p>"""
    last_modified_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp when the Lambda function was last modified. This field is in the UTC date string format <code>(2023-03-22T19:37:20.168Z)</code>.</p>"""
    revision_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The revision ID of the Lambda function version.</p>"""
    function_version: NotRequired["capo_guardduty.types.string.String"]
    """<p>The version of the Lambda function.</p>"""
    role: NotRequired["capo_guardduty.types.string.String"]
    """<p>The execution role of the Lambda function.</p>"""
    vpc_config: NotRequired["capo_guardduty.types.vpc_config.VpcConfig"]
    """<p>Amazon Virtual Private Cloud configuration details associated with your Lambda function.</p>"""
    tags: NotRequired["capo_guardduty.types.tags.Tags"]
    """<p>A list of tags attached to this resource, listed in the format of <code>key</code>:<code>value</code> pair.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LambdaDetails:
    out: LambdaDetails = {}  # type: ignore[typeddict-item]
    if data.get("functionArn") is not None:
        out["function_arn"] = data["functionArn"]
    if data.get("functionName") is not None:
        out["function_name"] = data["functionName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("lastModifiedAt") is not None:
        import capo_guardduty.types.timestamp

        out["last_modified_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["lastModifiedAt"]
        )
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    if data.get("functionVersion") is not None:
        out["function_version"] = data["functionVersion"]
    if data.get("role") is not None:
        out["role"] = data["role"]
    if data.get("vpcConfig") is not None:
        import capo_guardduty.types.vpc_config

        out["vpc_config"] = capo_guardduty.types.vpc_config._deserialize_json(
            data["vpcConfig"]
        )
    if data.get("tags") is not None:
        import capo_guardduty.types.tags

        out["tags"] = capo_guardduty.types.tags._deserialize_json(data["tags"])
    return out
