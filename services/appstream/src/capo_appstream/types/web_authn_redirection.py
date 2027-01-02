"""Generated from Smithy shape ``com.amazonaws.appstream#WebAuthnRedirection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.boolean_object
    import capo_appstream.types.process_compatibility_list


class WebAuthnRedirection(TypedDict, closed=True):
    enabled: NotRequired["capo_appstream.types.boolean_object.BooleanObject"]
    """<p>Specifies whether WebAuthn redirection is enabled for the stack.</p>"""
    process_compatibility_list: NotRequired[
        "capo_appstream.types.process_compatibility_list.ProcessCompatibilityList"
    ]
    """<p>The list of process executable names for which you enable WebAuthn redirection. For example, chrome.exe.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WebAuthnRedirection) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "process_compatibility_list" in value:
        import capo_appstream.types.process_compatibility_list

        out["ProcessCompatibilityList"] = (
            capo_appstream.types.process_compatibility_list._serialize_aws_json_1_1(
                value["process_compatibility_list"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> WebAuthnRedirection:
    out: WebAuthnRedirection = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("ProcessCompatibilityList") is not None:
        import capo_appstream.types.process_compatibility_list

        out["process_compatibility_list"] = (
            capo_appstream.types.process_compatibility_list._deserialize_aws_json_1_1(
                data["ProcessCompatibilityList"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebAuthnRedirection) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "process_compatibility_list" in value:
        import capo_appstream.types.process_compatibility_list

        out["ProcessCompatibilityList"] = (
            capo_appstream.types.process_compatibility_list._serialize_cbor(
                value["process_compatibility_list"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> WebAuthnRedirection:
    out: WebAuthnRedirection = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("ProcessCompatibilityList") is not None:
        import capo_appstream.types.process_compatibility_list

        out["process_compatibility_list"] = (
            capo_appstream.types.process_compatibility_list._deserialize_cbor(
                data["ProcessCompatibilityList"]
            )
        )
    return out
