"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListProfileSharesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.max_results
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.profile_arn
    import capo_wellarchitected.types.share_status
    import capo_wellarchitected.types.shared_with_prefix


class ListProfileSharesInput(TypedDict, closed=True):
    profile_arn: "capo_wellarchitected.types.profile_arn.ProfileArn"
    """<p>The profile ARN.</p>"""
    shared_with_prefix: NotRequired[
        "capo_wellarchitected.types.shared_with_prefix.SharedWithPrefix"
    ]
    """<p>The Amazon Web Services account ID, organization ID, or organizational unit (OU) ID with which the profile is shared.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]
    max_results: NotRequired["capo_wellarchitected.types.max_results.MaxResults"]
    """<p>The maximum number of results to return for this request.</p>"""
    status: NotRequired["capo_wellarchitected.types.share_status.ShareStatus"]


# --- restJson1 ser/de ---
def serialize_json(value: ListProfileSharesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListProfileSharesInput:
    out: ListProfileSharesInput = {}  # type: ignore[typeddict-item]
    if data.get("ProfileArn") is not None:
        out["profile_arn"] = data["ProfileArn"]
    else:
        out["profile_arn"] = ""
    if data.get("SharedWithPrefix") is not None:
        out["shared_with_prefix"] = data["SharedWithPrefix"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("Status") is not None:
        import capo_wellarchitected.types.share_status

        out["status"] = capo_wellarchitected.types.share_status.deserialize_json(
            data["Status"]
        )
    return out
