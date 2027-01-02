"""Generated from Smithy shape ``com.amazonaws.ec2#TrafficMirrorFilterRuleIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.traffic_mirror_filter_rule_id_with_resolver

TrafficMirrorFilterRuleIdList: TypeAlias = list[
    "capo_ec2.types.traffic_mirror_filter_rule_id_with_resolver.TrafficMirrorFilterRuleIdWithResolver"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: TrafficMirrorFilterRuleIdList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
