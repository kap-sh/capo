"""Generated from Smithy shape ``com.amazonaws.proton#UpdateServiceSyncBlockerInput``."""

from typing_extensions import TypedDict


class UpdateServiceSyncBlockerInput(TypedDict, closed=True):
    id: "str"
    """<p>The ID of the service sync blocker.</p>"""
    resolved_reason: "str"
    """<p>The reason the service sync blocker was resolved.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateServiceSyncBlockerInput) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["resolvedReason"] = value["resolved_reason"]
    return out
