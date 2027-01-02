"""Generated from Smithy shape ``com.amazonaws.context#AccessControlConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.access_control_list


class AccessControlConfig(TypedDict, closed=True):
    access_control_list: NotRequired[
        "capo_context.types.access_control_list.AccessControlList"
    ]
    """<p>Entries, each allowing or denying one principal.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AccessControlConfig) -> dict:
    out: dict = {}
    if "access_control_list" in value:
        import capo_context.types.access_control_list

        out["accessControlList"] = (
            capo_context.types.access_control_list._serialize_cbor(
                value["access_control_list"]
            )
        )
    return out


def _redact_sensitive(value: AccessControlConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "access_control_list" in value:
        import capo_context.types.access_control_list

        out["access_control_list"] = (
            capo_context.types.access_control_list._redact_sensitive(
                value["access_control_list"]
            )
        )
    return out
