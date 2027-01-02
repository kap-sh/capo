"""Generated from Smithy shape ``com.amazonaws.sagemaker#OfflineStoreStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.blocked_reason
    import capo_sagemaker.types.offline_store_status_value


class OfflineStoreStatus(TypedDict, closed=True):
    status: NotRequired[
        "capo_sagemaker.types.offline_store_status_value.OfflineStoreStatusValue"
    ]
    """<p>An <code>OfflineStore</code> status.</p>"""
    blocked_reason: NotRequired["capo_sagemaker.types.blocked_reason.BlockedReason"]
    """<p>The justification for why the OfflineStoreStatus is Blocked (if applicable).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OfflineStoreStatus:
    out: OfflineStoreStatus = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker.types.offline_store_status_value

        out["status"] = (
            capo_sagemaker.types.offline_store_status_value._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("BlockedReason") is not None:
        out["blocked_reason"] = data["BlockedReason"]
    return out
