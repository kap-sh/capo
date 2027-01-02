"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#RegisterTargetsOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element


class RegisterTargetsOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RegisterTargetsOutput:
    out: RegisterTargetsOutput = {}  # type: ignore[typeddict-item]
    return out
