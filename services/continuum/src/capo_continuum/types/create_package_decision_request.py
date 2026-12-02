"""Generated from Smithy shape ``com.amazonaws.continuum#CreatePackageDecisionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.client_token
    import capo_continuum.types.package_url


class CreatePackageDecisionRequest(TypedDict, closed=True):
    purl: "capo_continuum.types.package_url.PackageUrl"
    """<p>The package URL (purl) of the package version to evaluate, such as <code>pkg:npm/lodash@4.17.21</code>.</p>"""
    client_token: NotRequired["capo_continuum.types.client_token.ClientToken"]
    """<p>Idempotency token. Generated SDKs fill it automatically. Within one hour, the same token with the same parameters returns the original decision, and the same token with different parameters returns ValidationException. Requests without a token are rejected with ValidationException.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreatePackageDecisionRequest) -> dict:
    out: dict = {}
    out["purl"] = value["purl"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreatePackageDecisionRequest:
    out: CreatePackageDecisionRequest = {}  # type: ignore[typeddict-item]
    if data.get("purl") is not None:
        out["purl"] = data["purl"]
    else:
        out["purl"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
