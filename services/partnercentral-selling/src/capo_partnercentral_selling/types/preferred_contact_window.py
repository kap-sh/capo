"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#PreferredContactWindow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.contact_window


class PreferredContactWindow(TypedDict, closed=True):
    window: NotRequired[
        "capo_partnercentral_selling.types.contact_window.ContactWindow"
    ]
    """<p>The preferred time-of-day band for contact.</p>"""
    timezone: NotRequired["str"]
    """<p>The IANA time zone name that the window is expressed in, for example <code>America/Chicago</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PreferredContactWindow) -> dict:
    out: dict = {}
    if "window" in value:
        import capo_partnercentral_selling.types.contact_window

        out["Window"] = (
            capo_partnercentral_selling.types.contact_window._serialize_aws_json_1_0(
                value["window"]
            )
        )
    if "timezone" in value:
        out["Timezone"] = value["timezone"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> PreferredContactWindow:
    out: PreferredContactWindow = {}  # type: ignore[typeddict-item]
    if data.get("Window") is not None:
        import capo_partnercentral_selling.types.contact_window

        out["window"] = (
            capo_partnercentral_selling.types.contact_window._deserialize_aws_json_1_0(
                data["Window"]
            )
        )
    if data.get("Timezone") is not None:
        out["timezone"] = data["Timezone"]
    return out
