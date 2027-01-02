"""Generated from Smithy shape ``com.amazonaws.connect#EmailMessageReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.reference_arn
    import capo_connect.types.reference_key


class EmailMessageReference(TypedDict, closed=True):
    name: NotRequired["capo_connect.types.reference_key.ReferenceKey"]
    """<p>The name of the email message reference</p>"""
    arn: NotRequired["capo_connect.types.reference_arn.ReferenceArn"]
    """<p>The Amazon Resource Name (ARN) of the email message reference</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EmailMessageReference:
    out: EmailMessageReference = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
