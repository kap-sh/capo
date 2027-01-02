"""Generated from Smithy shape ``com.amazonaws.sesv2#DomainDeliverabilityTrackingOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.domain_deliverability_tracking_option

DomainDeliverabilityTrackingOptions: TypeAlias = list[
    "capo_sesv2.types.domain_deliverability_tracking_option.DomainDeliverabilityTrackingOption"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DomainDeliverabilityTrackingOptions) -> list:
    import capo_sesv2.types.domain_deliverability_tracking_option

    out: list = []
    for item in value:
        out.append(
            capo_sesv2.types.domain_deliverability_tracking_option._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> DomainDeliverabilityTrackingOptions:
    import capo_sesv2.types.domain_deliverability_tracking_option

    out: DomainDeliverabilityTrackingOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sesv2.types.domain_deliverability_tracking_option._deserialize_json(
                item
            )
        )
    return out
