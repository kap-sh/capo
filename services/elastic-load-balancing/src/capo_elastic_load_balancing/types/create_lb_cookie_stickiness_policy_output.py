"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#CreateLBCookieStickinessPolicyOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing._protocol.xml import Element


class CreateLBCookieStickinessPolicyOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateLBCookieStickinessPolicyOutput:
    out: CreateLBCookieStickinessPolicyOutput = {}  # type: ignore[typeddict-item]
    return out
