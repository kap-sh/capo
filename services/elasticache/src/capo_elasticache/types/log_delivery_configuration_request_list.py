"""Generated from Smithy shape ``com.amazonaws.elasticache#LogDeliveryConfigurationRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.log_delivery_configuration_request

LogDeliveryConfigurationRequestList: TypeAlias = list[
    "capo_elasticache.types.log_delivery_configuration_request.LogDeliveryConfigurationRequest"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: LogDeliveryConfigurationRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    import capo_elasticache.types.log_delivery_configuration_request

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.log_delivery_configuration_request._serialize_query(
            item, pairs, f"{prefix}.LogDeliveryConfigurationRequest.{n}"
        )


def _serialize_query_flat(
    value: LogDeliveryConfigurationRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    import capo_elasticache.types.log_delivery_configuration_request

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.log_delivery_configuration_request._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
