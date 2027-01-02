"""Generated from Smithy shape ``com.amazonaws.applicationsignals#CanaryEntity``."""

from typing_extensions import TypedDict


class CanaryEntity(TypedDict, closed=True):
    canary_name: "str"
    """<p>The name of the CloudWatch Synthetics canary.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CanaryEntity) -> dict:
    out: dict = {}
    out["CanaryName"] = value["canary_name"]
    return out
