"""Generated from Smithy shape ``com.amazonaws.iotevents#RecipientDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.sso_identity


class RecipientDetail(TypedDict, closed=True):
    sso_identity: NotRequired["capo_iot_events.types.sso_identity.SSOIdentity"]
    """<p>The AWS Single Sign-On (AWS SSO) authentication information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecipientDetail) -> dict:
    out: dict = {}
    if "sso_identity" in value:
        import capo_iot_events.types.sso_identity

        out["ssoIdentity"] = capo_iot_events.types.sso_identity._serialize_json(
            value["sso_identity"]
        )
    return out


def _deserialize_json(data: dict) -> RecipientDetail:
    out: RecipientDetail = {}  # type: ignore[typeddict-item]
    if data.get("ssoIdentity") is not None:
        import capo_iot_events.types.sso_identity

        out["sso_identity"] = capo_iot_events.types.sso_identity._deserialize_json(
            data["ssoIdentity"]
        )
    return out
