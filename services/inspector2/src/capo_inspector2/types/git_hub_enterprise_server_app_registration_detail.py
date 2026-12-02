"""Generated from Smithy shape ``com.amazonaws.inspector2#GitHubEnterpriseServerAppRegistrationDetail``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.git_hub_enterprise_server_manifest_code


class GitHubEnterpriseServerAppRegistrationDetail(TypedDict, closed=True):
    manifest_code: "capo_inspector2.types.git_hub_enterprise_server_manifest_code.GitHubEnterpriseServerManifestCode"
    """<p>The manifest code used to register the GitHub App on the GitHub Enterprise Server instance.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GitHubEnterpriseServerAppRegistrationDetail) -> dict:
    out: dict = {}
    out["manifestCode"] = value["manifest_code"]
    return out


def deserialize_json(data: dict) -> GitHubEnterpriseServerAppRegistrationDetail:
    out: GitHubEnterpriseServerAppRegistrationDetail = {}  # type: ignore[typeddict-item]
    if data.get("manifestCode") is not None:
        out["manifest_code"] = data["manifestCode"]
    else:
        out["manifest_code"] = ""
    return out


def redact_sensitive(
    value: GitHubEnterpriseServerAppRegistrationDetail,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "manifest_code" in value:
        out["manifest_code"] = "*** Sensitive Data Redacted ***"
    return out
