"""Generated from Smithy shape ``com.amazonaws.appmonetization#EntitlementMetricsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.entitlement_metric_status

EntitlementMetricsList: TypeAlias = list[
    "capo_appmonetization.types.entitlement_metric_status.EntitlementMetricStatus"
]


# --- restJson1 ser/de ---
def serialize_json(value: EntitlementMetricsList) -> list:
    import capo_appmonetization.types.entitlement_metric_status

    out: list = []
    for item in value:
        out.append(
            capo_appmonetization.types.entitlement_metric_status.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> EntitlementMetricsList:
    import capo_appmonetization.types.entitlement_metric_status

    out: EntitlementMetricsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appmonetization.types.entitlement_metric_status.deserialize_json(item)
        )
    return out
