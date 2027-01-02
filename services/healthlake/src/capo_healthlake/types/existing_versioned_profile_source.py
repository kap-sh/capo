"""Generated from Smithy shape ``com.amazonaws.healthlake#ExistingVersionedProfileSource``."""

from typing_extensions import TypedDict


class ExistingVersionedProfileSource(TypedDict, closed=True):
    profile_id: "str"
    """<p>The unique identifier of the existing profile to clone from.</p>"""
    version: "int"
    """<p>The version number of the existing profile to clone from.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExistingVersionedProfileSource) -> dict:
    out: dict = {}
    out["ProfileId"] = value["profile_id"]
    out["Version"] = value["version"]
    return out
