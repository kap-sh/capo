"""Generated from Smithy shape ``com.amazonaws.assurance#BatchGetCommentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.comment_key_list
    import capo_assurance.types.environment_arn
    import capo_assurance.types.project_name


class BatchGetCommentInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    keys: "capo_assurance.types.comment_key_list.CommentKeyList"
    """<p>The comments to retrieve, 1 to 100 per request. Keys must be unique within a request.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetCommentInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    import capo_assurance.types.comment_key_list

    out["keys"] = capo_assurance.types.comment_key_list._serialize_cbor(value["keys"])
    return out
