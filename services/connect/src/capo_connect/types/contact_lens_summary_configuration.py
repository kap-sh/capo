"""Generated from Smithy shape ``com.amazonaws.connect#ContactLensSummaryConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_lens_summary_mode_list


class ContactLensSummaryConfiguration(TypedDict, closed=True):
    summary_modes: NotRequired[
        "capo_connect.types.contact_lens_summary_mode_list.ContactLensSummaryModeList"
    ]
    """<p>The conversational analytics summary modes enabled for the contact. Valid values: <code>PostContact</code> | <code>AutomatedInteraction</code> | <code>ContactChain</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactLensSummaryConfiguration:
    out: ContactLensSummaryConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("SummaryModes") is not None:
        import capo_connect.types.contact_lens_summary_mode_list

        out["summary_modes"] = (
            capo_connect.types.contact_lens_summary_mode_list._deserialize_json(
                data["SummaryModes"]
            )
        )
    return out
