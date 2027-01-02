"""Generated from Smithy shape ``com.amazonaws.coda#RenewalStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The renewal status of a delegation, which is independent of its lifecycle status.</p>"""
RenewalStatus: TypeAlias = Literal[
    "PENDING_RENEWAL",
    "RENEWED",
    "RENEWAL_REJECTED",
    "RENEWAL_REQUEST_EXPIRED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RenewalStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> RenewalStatus:
    return cast(RenewalStatus, data)
