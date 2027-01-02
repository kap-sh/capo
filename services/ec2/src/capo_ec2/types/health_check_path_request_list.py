"""Generated from Smithy shape ``com.amazonaws.ec2#HealthCheckPathRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.health_check_path_request_object

HealthCheckPathRequestList: TypeAlias = list[
    "capo_ec2.types.health_check_path_request_object.HealthCheckPathRequestObject"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: HealthCheckPathRequestList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.health_check_path_request_object

        capo_ec2.types.health_check_path_request_object._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
