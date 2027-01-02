"""Generated from Smithy shape ``com.amazonaws.ec2#TrafficMirrorSessionFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.traffic_mirror_session_field

TrafficMirrorSessionFieldList: TypeAlias = list[
    "capo_ec2.types.traffic_mirror_session_field.TrafficMirrorSessionField"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: TrafficMirrorSessionFieldList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.traffic_mirror_session_field

        capo_ec2.types.traffic_mirror_session_field._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
