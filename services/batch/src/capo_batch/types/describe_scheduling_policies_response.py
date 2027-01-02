"""Generated from Smithy shape ``com.amazonaws.batch#DescribeSchedulingPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.scheduling_policy_detail_list


class DescribeSchedulingPoliciesResponse(TypedDict, closed=True):
    scheduling_policies: NotRequired[
        "capo_batch.types.scheduling_policy_detail_list.SchedulingPolicyDetailList"
    ]
    """<p>The list of scheduling policies.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSchedulingPoliciesResponse:
    out: DescribeSchedulingPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("schedulingPolicies") is not None:
        import capo_batch.types.scheduling_policy_detail_list

        out["scheduling_policies"] = (
            capo_batch.types.scheduling_policy_detail_list._deserialize_json(
                data["schedulingPolicies"]
            )
        )
    return out
