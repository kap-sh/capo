"""Generated from Smithy shape ``com.amazonaws.dsql#VersionEntryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.mvr_version
    import capo_dsql.types.version_action
    import capo_dsql.types.version_status


class VersionEntryResponse(TypedDict, closed=True):
    version: "capo_dsql.types.mvr_version.MvrVersion"
    """<p>The major version, such as <code>MVR.2026.1</code>.</p>"""
    action: "capo_dsql.types.version_action.VersionAction"
    """<p>The most recent action for the version. The following actions are available:</p> <dl> <dt>DEFAULT</dt> <dd> <p>The version accepts connections and is the default for new connections.</p> </dd> <dt>ALLOW</dt> <dd> <p>The version accepts connections that request it, but isn't the default.</p> </dd> <dt>DRAIN</dt> <dd> <p>The version stops accepting new connections and ends existing connections.</p> </dd> <dt>CANCEL</dt> <dd> <p>Aurora DSQL removes the version because the upgrade to it was canceled.</p> </dd> <dt>DECOMMISSION</dt> <dd> <p>Aurora DSQL retires the version permanently.</p> </dd> </dl>"""
    status: "capo_dsql.types.version_status.VersionStatus"
    """<p>The status of the action. The following statuses are available:</p> <dl> <dt>IN_PROGRESS</dt> <dd> <p>The action is in progress.</p> </dd> <dt>PENDING_MULTI_REGION_SYNC</dt> <dd> <p>In a multi-Region cluster, the action is waiting for the peer clusters.</p> </dd> <dt>COMPLETE</dt> <dd> <p>The action is complete.</p> </dd> <dt>FAILED</dt> <dd> <p>The action failed.</p> </dd> </dl>"""
    status_reason: NotRequired["str"]
    """<p>More information about the status, such as why the action failed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: VersionEntryResponse) -> dict:
    out: dict = {}
    out["version"] = value["version"]
    import capo_dsql.types.version_action

    out["action"] = capo_dsql.types.version_action.serialize_json(value["action"])
    import capo_dsql.types.version_status

    out["status"] = capo_dsql.types.version_status.serialize_json(value["status"])
    if "status_reason" in value:
        out["statusReason"] = value["status_reason"]
    return out


def deserialize_json(data: dict) -> VersionEntryResponse:
    out: VersionEntryResponse = {}  # type: ignore[typeddict-item]
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = ""
    if data.get("action") is not None:
        import capo_dsql.types.version_action

        out["action"] = capo_dsql.types.version_action.deserialize_json(data["action"])
    else:
        import typing

        out["action"] = typing.cast("capo_dsql.types.version_action.VersionAction", "")
    if data.get("status") is not None:
        import capo_dsql.types.version_status

        out["status"] = capo_dsql.types.version_status.deserialize_json(data["status"])
    else:
        import typing

        out["status"] = typing.cast("capo_dsql.types.version_status.VersionStatus", "")
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out
