"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#OrderByList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.order_by_element

OrderByList: TypeAlias = list[
    "capo_application_discovery_service.types.order_by_element.OrderByElement"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrderByList) -> list:
    import capo_application_discovery_service.types.order_by_element

    out: list = []
    for item in value:
        out.append(
            capo_application_discovery_service.types.order_by_element._serialize_aws_json_1_1(
                item
            )
        )
    return out
