"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CodegenDependency``."""

from typing_extensions import NotRequired, TypedDict


class CodegenDependency(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>Name of the dependency package.</p>"""
    supported_version: NotRequired["str"]
    """<p>Indicates the version of the supported dependency package.</p>"""
    is_sem_ver: NotRequired["bool"]
    """<p>Determines if the dependency package is using Semantic versioning. If set to true, it indicates that the dependency package uses Semantic versioning.</p>"""
    reason: NotRequired["str"]
    """<p>Indicates the reason to include the dependency package in your project code.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodegenDependency:
    out: CodegenDependency = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("supportedVersion") is not None:
        out["supported_version"] = data["supportedVersion"]
    if data.get("isSemVer") is not None:
        out["is_sem_ver"] = data["isSemVer"]
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
