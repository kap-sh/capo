"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DeleteResourcePolicyStatementResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.amazon_resource_name
    import capo_lex_models_v2.types.revision_id


class DeleteResourcePolicyStatementResponse(TypedDict, closed=True):
    resource_arn: NotRequired[
        "capo_lex_models_v2.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The Amazon Resource Name (ARN) of the bot or bot alias that the resource policy statement was removed from.</p>"""
    revision_id: NotRequired["capo_lex_models_v2.types.revision_id.RevisionId"]
    """<p>The current revision of the resource policy. Use the revision ID to make sure that you are updating the most current version of a resource policy when you add a policy statement to a resource, delete a resource, or update a resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteResourcePolicyStatementResponse:
    out: DeleteResourcePolicyStatementResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    return out
