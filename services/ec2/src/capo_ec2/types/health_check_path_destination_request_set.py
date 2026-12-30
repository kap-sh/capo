"""Generated from Smithy shape ``com.amazonaws.ec2#HealthCheckPathDestinationRequestSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.health_check_path_destination_request_object

HealthCheckPathDestinationRequestSet: TypeAlias = list[
    "capo_ec2.types.health_check_path_destination_request_object.HealthCheckPathDestinationRequestObject"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: HealthCheckPathDestinationRequestSet,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.health_check_path_destination_request_object

        capo_ec2.types.health_check_path_destination_request_object.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
