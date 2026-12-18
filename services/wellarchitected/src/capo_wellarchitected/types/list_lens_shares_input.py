"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListLensSharesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.max_results
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.share_status
    import capo_wellarchitected.types.shared_with_prefix


class ListLensSharesInput(TypedDict, closed=True):
    lens_alias: "capo_wellarchitected.types.lens_alias.LensAlias"
    shared_with_prefix: NotRequired[
        "capo_wellarchitected.types.shared_with_prefix.SharedWithPrefix"
    ]
    """<p>The Amazon Web Services account ID, organization ID, or organizational unit (OU) ID with which the lens is shared.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]
    max_results: NotRequired["capo_wellarchitected.types.max_results.MaxResults"]
    """<p>The maximum number of results to return for this request.</p>"""
    status: NotRequired["capo_wellarchitected.types.share_status.ShareStatus"]


# --- restJson1 ser/de ---
def serialize_json(value: ListLensSharesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListLensSharesInput:
    out: ListLensSharesInput = {}  # type: ignore[typeddict-item]
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    else:
        out["lens_alias"] = ""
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
