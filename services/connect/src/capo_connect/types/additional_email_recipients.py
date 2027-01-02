"""Generated from Smithy shape ``com.amazonaws.connect#AdditionalEmailRecipients``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.email_recipients_list


class AdditionalEmailRecipients(TypedDict, closed=True):
    to_list: NotRequired["capo_connect.types.email_recipients_list.EmailRecipientsList"]
    """<p>List of additional TO email recipients for an email contact.</p>"""
    cc_list: NotRequired["capo_connect.types.email_recipients_list.EmailRecipientsList"]
    """<p>List of additional CC email recipients for an email contact.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AdditionalEmailRecipients:
    out: AdditionalEmailRecipients = {}  # type: ignore[typeddict-item]
    if data.get("ToList") is not None:
        import capo_connect.types.email_recipients_list

        out["to_list"] = capo_connect.types.email_recipients_list._deserialize_json(
            data["ToList"]
        )
    if data.get("CcList") is not None:
        import capo_connect.types.email_recipients_list

        out["cc_list"] = capo_connect.types.email_recipients_list._deserialize_json(
            data["CcList"]
        )
    return out
