"""Generated from Smithy shape ``com.amazonaws.ec2#PerformanceFactorReferenceSetRequest``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.performance_factor_reference_request

PerformanceFactorReferenceSetRequest: TypeAlias = list[
    "capo_ec2.types.performance_factor_reference_request.PerformanceFactorReferenceRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: PerformanceFactorReferenceSetRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.performance_factor_reference_request

        capo_ec2.types.performance_factor_reference_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_ec2_query(el: Element) -> PerformanceFactorReferenceSetRequest:
    import capo_ec2.types.performance_factor_reference_request

    out: PerformanceFactorReferenceSetRequest = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.performance_factor_reference_request._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> PerformanceFactorReferenceSetRequest:
    import capo_ec2.types.performance_factor_reference_request

    out: PerformanceFactorReferenceSetRequest = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.performance_factor_reference_request._deserialize_ec2_query(
                child
            )
        )
    return out
