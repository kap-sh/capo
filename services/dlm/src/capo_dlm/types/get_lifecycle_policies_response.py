"""Generated from Smithy shape ``com.amazonaws.dlm#GetLifecyclePoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.lifecycle_policy_summary_list


class GetLifecyclePoliciesResponse(TypedDict, closed=True):
    policies: NotRequired[
        "capo_dlm.types.lifecycle_policy_summary_list.LifecyclePolicySummaryList"
    ]
    """<p>Summary information about the lifecycle policies.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLifecyclePoliciesResponse:
    out: GetLifecyclePoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Policies") is not None:
        import capo_dlm.types.lifecycle_policy_summary_list

        out["policies"] = (
            capo_dlm.types.lifecycle_policy_summary_list._deserialize_json(
                data["Policies"]
            )
        )
    return out
