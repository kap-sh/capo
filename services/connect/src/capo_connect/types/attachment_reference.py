"""Generated from Smithy shape ``com.amazonaws.connect#AttachmentReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.reference_arn
    import capo_connect.types.reference_key
    import capo_connect.types.reference_status
    import capo_connect.types.reference_value


class AttachmentReference(TypedDict, closed=True):
    name: NotRequired["capo_connect.types.reference_key.ReferenceKey"]
    """<p>Identifier of the attachment reference.</p>"""
    value: NotRequired["capo_connect.types.reference_value.ReferenceValue"]
    """<p>The location path of the attachment reference.</p>"""
    status: NotRequired["capo_connect.types.reference_status.ReferenceStatus"]
    """<p>Status of the attachment reference type.</p>"""
    arn: NotRequired["capo_connect.types.reference_arn.ReferenceArn"]
    """<p>The Amazon Resource Name (ARN) of the attachment reference.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AttachmentReference:
    out: AttachmentReference = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Status") is not None:
        import capo_connect.types.reference_status

        out["status"] = capo_connect.types.reference_status._deserialize_json(
            data["Status"]
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
