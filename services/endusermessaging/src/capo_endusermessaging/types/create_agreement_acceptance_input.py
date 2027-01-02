"""Generated from Smithy shape ``com.amazonaws.endusermessaging#CreateAgreementAcceptanceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.agreement_name
    import capo_endusermessaging.types.tag_list


class CreateAgreementAcceptanceInput(TypedDict, closed=True):
    agreement_name: "capo_endusermessaging.types.agreement_name.AgreementName"
    """<p>The name of the agreement to accept.</p>"""
    tags: NotRequired["capo_endusermessaging.types.tag_list.TagList"]
    """<p>An array of key and value pair tags that you associate with the agreement acceptance.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAgreementAcceptanceInput) -> dict:
    out: dict = {}
    out["agreementName"] = value["agreement_name"]
    if "tags" in value:
        import capo_endusermessaging.types.tag_list

        out["tags"] = capo_endusermessaging.types.tag_list._serialize_json(
            value["tags"]
        )
    return out
