"""Generated from Smithy shape ``com.amazonaws.ec2#TrafficMirrorFilterRuleFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.traffic_mirror_filter_rule_field

TrafficMirrorFilterRuleFieldList: TypeAlias = list[
    "capo_ec2.types.traffic_mirror_filter_rule_field.TrafficMirrorFilterRuleField"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: TrafficMirrorFilterRuleFieldList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.traffic_mirror_filter_rule_field

        capo_ec2.types.traffic_mirror_filter_rule_field._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
