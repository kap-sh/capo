"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#CreateAppCookieStickinessPolicyOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing._protocol.xml import Element


class CreateAppCookieStickinessPolicyOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateAppCookieStickinessPolicyOutput:
    out: CreateAppCookieStickinessPolicyOutput = {}  # type: ignore[typeddict-item]
    return out
