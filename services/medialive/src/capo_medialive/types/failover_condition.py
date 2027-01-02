"""Generated from Smithy shape ``com.amazonaws.medialive#FailoverCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.failover_condition_settings


class FailoverCondition(TypedDict, closed=True):
    failover_condition_settings: NotRequired[
        "capo_medialive.types.failover_condition_settings.FailoverConditionSettings"
    ]
    """Failover condition type-specific settings."""


# --- restJson1 ser/de ---
def _serialize_json(value: FailoverCondition) -> dict:
    out: dict = {}
    if "failover_condition_settings" in value:
        import capo_medialive.types.failover_condition_settings

        out["failoverConditionSettings"] = (
            capo_medialive.types.failover_condition_settings._serialize_json(
                value["failover_condition_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> FailoverCondition:
    out: FailoverCondition = {}  # type: ignore[typeddict-item]
    if data.get("failoverConditionSettings") is not None:
        import capo_medialive.types.failover_condition_settings

        out["failover_condition_settings"] = (
            capo_medialive.types.failover_condition_settings._deserialize_json(
                data["failoverConditionSettings"]
            )
        )
    return out
