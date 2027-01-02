"""Generated from Smithy shape ``com.amazonaws.cloudhsm#GetConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.string


class GetConfigResponse(TypedDict, closed=True):
    config_type: NotRequired["capo_cloudhsm.types.string.String"]
    """<p>The type of credentials.</p>"""
    config_file: NotRequired["capo_cloudhsm.types.string.String"]
    """<p>The chrystoki.conf configuration file.</p>"""
    config_cred: NotRequired["capo_cloudhsm.types.string.String"]
    """<p>The certificate file containing the server.pem files of the HSMs.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetConfigResponse:
    out: GetConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigType") is not None:
        out["config_type"] = data["ConfigType"]
    if data.get("ConfigFile") is not None:
        out["config_file"] = data["ConfigFile"]
    if data.get("ConfigCred") is not None:
        out["config_cred"] = data["ConfigCred"]
    return out
