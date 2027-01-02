"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerIdsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.route_server_id

RouteServerIdsList: TypeAlias = list["capo_ec2.types.route_server_id.RouteServerId"]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RouteServerIdsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
