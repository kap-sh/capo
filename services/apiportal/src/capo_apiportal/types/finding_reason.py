"""Generated from Smithy shape ``com.amazonaws.apiportal#FindingReason``."""

from typing import Literal, TypeAlias, cast

"""Why a posture is not satisfied, or why no verdict was reached. Present only when `postureStatus` is `FALSE` or `INSUFFICIENT_DATA`. New reasons may be added over time, so clients MUST treat any unrecognized value as `UNKNOWN` and fall back to generic handling."""
FindingReason: TypeAlias = Literal[
    "AUTHENTICATION_NOT_CONFIGURED",
    "REQUEST_VALIDATION_NOT_ENABLED",
    "API_KEY_NOT_CONFIGURED",
    "THROTTLING_NOT_ENABLED",
    "THROTTLING_RATE_LIMIT_NOT_SET",
    "THROTTLING_BURST_LIMIT_NOT_SET",
    "RESPONSE_CACHING_NOT_ENABLED",
    "STAGE_WAF_NOT_ASSOCIATED",
    "STAGE_ACCESS_LOGGING_NOT_ENABLED",
    "PRIVATE_API_RESOURCE_POLICY_MISSING",
    "REST_API_TLS_BELOW_1_2",
    "LOAD_BALANCER_WAF_NOT_ASSOCIATED",
    "LISTENER_TLS_BELOW_1_2",
    "DISTRIBUTION_TLS_BELOW_1_2",
    "DISTRIBUTION_WAF_NOT_ASSOCIATED",
    "DISTRIBUTION_SERVES_PLAINTEXT_HTTP",
    "DISTRIBUTION_ACCESS_LOGGING_NOT_ENABLED",
    "GEO_RESTRICTION_NOT_CONFIGURED",
    "UNKNOWN",
]


# --- restJson1 ser/de ---
def serialize_json(value: FindingReason) -> str:
    return value


def deserialize_json(data: str) -> FindingReason:
    return cast(FindingReason, data)
