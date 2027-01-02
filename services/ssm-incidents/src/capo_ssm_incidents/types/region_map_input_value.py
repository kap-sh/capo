"""Generated from Smithy shape ``com.amazonaws.ssmincidents#RegionMapInputValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_incidents.types.sse_kms_key


class RegionMapInputValue(TypedDict, closed=True):
    sse_kms_key_id: NotRequired["capo_ssm_incidents.types.sse_kms_key.SseKmsKey"]
    """<p>The KMS key used to encrypt the data in your replication set.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegionMapInputValue) -> dict:
    out: dict = {}
    if "sse_kms_key_id" in value:
        out["sseKmsKeyId"] = value["sse_kms_key_id"]
    return out
