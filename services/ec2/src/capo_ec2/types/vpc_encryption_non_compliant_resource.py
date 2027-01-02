"""Generated from Smithy shape ``com.amazonaws.ec2#VpcEncryptionNonCompliantResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class VpcEncryptionNonCompliantResource(TypedDict, closed=True):
    id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the non-compliant resource.</p>"""
    type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of the non-compliant resource.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description of the non-compliant resource.</p>"""
    is_excludable: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the resource can be excluded from encryption enforcement.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpcEncryptionNonCompliantResource:
    out: VpcEncryptionNonCompliantResource = {}  # type: ignore[typeddict-item]
    child_id = el.find("id")
    if child_id is not None:
        out["id"] = str(child_id.text or "")
    child_type = el.find("type")
    if child_type is not None:
        out["type"] = str(child_type.text or "")
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_is_excludable = el.find("isExcludable")
    if child_is_excludable is not None:
        out["is_excludable"] = (child_is_excludable.text or "").lower() == "true"
    return out
