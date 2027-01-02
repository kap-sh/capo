"""Generated from Smithy shape ``com.amazonaws.ec2#Phase2IntegrityAlgorithmsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.phase2_integrity_algorithms_list_value

Phase2IntegrityAlgorithmsList: TypeAlias = list[
    "capo_ec2.types.phase2_integrity_algorithms_list_value.Phase2IntegrityAlgorithmsListValue"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> Phase2IntegrityAlgorithmsList:
    import capo_ec2.types.phase2_integrity_algorithms_list_value

    out: Phase2IntegrityAlgorithmsList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.phase2_integrity_algorithms_list_value._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> Phase2IntegrityAlgorithmsList:
    import capo_ec2.types.phase2_integrity_algorithms_list_value

    out: Phase2IntegrityAlgorithmsList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.phase2_integrity_algorithms_list_value._deserialize_ec2_query(
                child
            )
        )
    return out
