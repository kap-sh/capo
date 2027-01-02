"""Generated from Smithy shape ``com.amazonaws.rekognition#PutProjectPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.project_policy_revision_id


class PutProjectPolicyResponse(TypedDict, closed=True):
    policy_revision_id: NotRequired[
        "capo_rekognition.types.project_policy_revision_id.ProjectPolicyRevisionId"
    ]
    """<p>The ID of the project policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutProjectPolicyResponse:
    out: PutProjectPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyRevisionId") is not None:
        out["policy_revision_id"] = data["PolicyRevisionId"]
    return out
