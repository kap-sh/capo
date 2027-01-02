"""Generated from Smithy shape ``com.amazonaws.acm#OtherName``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.string


class OtherName(TypedDict, closed=True):
    object_identifier: NotRequired["capo_acm.types.string.String"]
    """<p>Specifies an OID.</p>"""
    value: NotRequired["capo_acm.types.string.String"]
    """<p>Specifies an OID value.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OtherName:
    out: OtherName = {}  # type: ignore[typeddict-item]
    if data.get("ObjectIdentifier") is not None:
        out["object_identifier"] = data["ObjectIdentifier"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
