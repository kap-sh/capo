"""Generated from Smithy shape ``com.amazonaws.batch#QuotaSharePreemptionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.quota_share_in_share_preemption_state


class QuotaSharePreemptionConfiguration(TypedDict, closed=True):
    in_share_preemption: NotRequired[
        "capo_batch.types.quota_share_in_share_preemption_state.QuotaShareInSharePreemptionState"
    ]
    """<p>Specifies whether jobs within a quota share can be preempted by another, higher priority job in the same quota share.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QuotaSharePreemptionConfiguration) -> dict:
    out: dict = {}
    if "in_share_preemption" in value:
        import capo_batch.types.quota_share_in_share_preemption_state

        out["inSharePreemption"] = (
            capo_batch.types.quota_share_in_share_preemption_state._serialize_json(
                value["in_share_preemption"]
            )
        )
    return out


def _deserialize_json(data: dict) -> QuotaSharePreemptionConfiguration:
    out: QuotaSharePreemptionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("inSharePreemption") is not None:
        import capo_batch.types.quota_share_in_share_preemption_state

        out["in_share_preemption"] = (
            capo_batch.types.quota_share_in_share_preemption_state._deserialize_json(
                data["inSharePreemption"]
            )
        )
    return out
