"""Generated from Smithy shape ``com.amazonaws.qconnect#UpdateSessionDataRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.runtime_session_data_list
    import capo_qconnect.types.session_data_namespace
    import capo_qconnect.types.uuid_or_arn


class UpdateSessionDataRequest(TypedDict, closed=True):
    assistant_id: "capo_qconnect.types.uuid_or_arn.UuidOrArn"
    """<p>The identifier of the Amazon Q in Connect assistant. Can be either the ID or the ARN. URLs cannot contain the ARN.</p>"""
    session_id: "capo_qconnect.types.uuid_or_arn.UuidOrArn"
    """<p>The identifier of the session. Can be either the ID or the ARN. URLs cannot contain the ARN.</p>"""
    namespace: NotRequired[
        "capo_qconnect.types.session_data_namespace.SessionDataNamespace"
    ]
    """<p>The namespace into which the session data is stored. Supported namespaces are: Custom</p>"""
    data: "capo_qconnect.types.runtime_session_data_list.RuntimeSessionDataList"
    """<p>The data stored on the Amazon Q in Connect Session.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSessionDataRequest) -> dict:
    out: dict = {}
    if "namespace" in value:
        out["namespace"] = value["namespace"]
    import capo_qconnect.types.runtime_session_data_list

    out["data"] = capo_qconnect.types.runtime_session_data_list._serialize_json(
        value["data"]
    )
    return out


def _redact_sensitive(value: UpdateSessionDataRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "data" in value:
        import capo_qconnect.types.runtime_session_data_list

        out["data"] = capo_qconnect.types.runtime_session_data_list._redact_sensitive(
            value["data"]
        )
    return out
