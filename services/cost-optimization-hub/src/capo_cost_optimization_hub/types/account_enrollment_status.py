"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#AccountEnrollmentStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cost_optimization_hub.types.account_id
    import capo_cost_optimization_hub.types.enrollment_status


class AccountEnrollmentStatus(TypedDict, closed=True):
    account_id: NotRequired["capo_cost_optimization_hub.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID.</p>"""
    status: NotRequired[
        "capo_cost_optimization_hub.types.enrollment_status.EnrollmentStatus"
    ]
    """<p>The account enrollment status.</p>"""
    last_updated_timestamp: NotRequired["datetime.datetime"]
    """<p>The time when the account enrollment status was last updated.</p>"""
    created_timestamp: NotRequired["datetime.datetime"]
    """<p>The time when the account enrollment status was created.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AccountEnrollmentStatus:
    out: AccountEnrollmentStatus = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("status") is not None:
        import capo_cost_optimization_hub.types.enrollment_status

        out["status"] = (
            capo_cost_optimization_hub.types.enrollment_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    if data.get("lastUpdatedTimestamp") is not None:
        import capo_cost_optimization_hub.types._prelude.timestamp

        out["last_updated_timestamp"] = (
            capo_cost_optimization_hub.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["lastUpdatedTimestamp"]
            )
        )
    if data.get("createdTimestamp") is not None:
        import capo_cost_optimization_hub.types._prelude.timestamp

        out["created_timestamp"] = (
            capo_cost_optimization_hub.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["createdTimestamp"]
            )
        )
    return out
