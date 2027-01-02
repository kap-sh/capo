"""Generated from Smithy shape ``com.amazonaws.acm#CustomAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.string


class CustomAttribute(TypedDict, closed=True):
    object_identifier: NotRequired["capo_acm.types.string.String"]
    """<p>Specifies the object identifier (OID) of the attribute type of the relative distinguished name (RDN).</p>"""
    value: NotRequired["capo_acm.types.string.String"]
    """<p>Specifies the attribute value of relative distinguished name (RDN).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CustomAttribute:
    out: CustomAttribute = {}  # type: ignore[typeddict-item]
    if data.get("ObjectIdentifier") is not None:
        out["object_identifier"] = data["ObjectIdentifier"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
