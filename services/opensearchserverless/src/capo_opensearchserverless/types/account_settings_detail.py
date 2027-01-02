"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#AccountSettingsDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.capacity_limits


class AccountSettingsDetail(TypedDict, closed=True):
    capacity_limits: NotRequired[
        "capo_opensearchserverless.types.capacity_limits.CapacityLimits"
    ]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AccountSettingsDetail:
    out: AccountSettingsDetail = {}  # type: ignore[typeddict-item]
    if data.get("capacityLimits") is not None:
        import capo_opensearchserverless.types.capacity_limits

        out["capacity_limits"] = (
            capo_opensearchserverless.types.capacity_limits._deserialize_aws_json_1_0(
                data["capacityLimits"]
            )
        )
    return out
