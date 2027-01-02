"""Generated from Smithy shape ``com.amazonaws.backupgateway#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_gateway.types.resource_arn
    import capo_backup_gateway.types.tags


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_backup_gateway.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource to tag.</p>"""
    tags: "capo_backup_gateway.types.tags.Tags"
    """<p>A list of tags to assign to the resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagResourceInput) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_backup_gateway.types.tags

    out["Tags"] = capo_backup_gateway.types.tags._serialize_aws_json_1_0(value["tags"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceInput) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_backup_gateway.types.tags

    out["Tags"] = capo_backup_gateway.types.tags._serialize_cbor(value["tags"])
    return out
