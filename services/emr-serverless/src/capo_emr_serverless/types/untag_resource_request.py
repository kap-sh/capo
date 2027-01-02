"""Generated from Smithy shape ``com.amazonaws.emrserverless#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_emr_serverless.types.resource_arn
    import capo_emr_serverless.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_emr_serverless.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) that identifies the resource to list the tags for. Currently, the supported resources are Amazon EMR Serverless applications and job runs.</p>"""
    tag_keys: "capo_emr_serverless.types.tag_key_list.TagKeyList"
    """<p>The keys of the tags to be removed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
