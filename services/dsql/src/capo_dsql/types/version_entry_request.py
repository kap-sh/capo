"""Generated from Smithy shape ``com.amazonaws.dsql#VersionEntryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.mvr_version
    import capo_dsql.types.version_action


class VersionEntryRequest(TypedDict, closed=True):
    version: "capo_dsql.types.mvr_version.MvrVersion"
    """<p>The major version, such as <code>MVR.2026.1</code>.</p>"""
    action: "capo_dsql.types.version_action.VersionAction"
    """<p>The action for the version. You can specify the following actions:</p> <dl> <dt>DEFAULT</dt> <dd> <p>The version accepts connections and is the default for new connections. Exactly one version in the list must have this action.</p> </dd> <dt>ALLOW</dt> <dd> <p>The version accepts connections that request it, but isn't the default.</p> </dd> <dt>DRAIN</dt> <dd> <p>The version stops accepting new connections and ends existing connections.</p> </dd> <dt>DECOMMISSION</dt> <dd> <p>Aurora DSQL retires the version permanently. You can't undo this action.</p> </dd> </dl> <p>You can't specify <code>CANCEL</code>, which appears only in responses. To cancel an upgrade, omit the new version from the list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VersionEntryRequest) -> dict:
    out: dict = {}
    out["version"] = value["version"]
    import capo_dsql.types.version_action

    out["action"] = capo_dsql.types.version_action._serialize_json(value["action"])
    return out
