"""Generated from Smithy shape ``com.amazonaws.continuum#PatchBody``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.artifact_sha256
    import capo_continuum.types.build_repository_name
    import capo_continuum.types.issue_artifact_content
    import capo_continuum.types.patch_delivery
    import capo_continuum.types.patch_format


class PatchBody(TypedDict, closed=True):
    patch: "capo_continuum.types.issue_artifact_content.IssueArtifactContent"
    """<p>The patch.</p>"""
    format: NotRequired["capo_continuum.types.patch_format.PatchFormat"]
    """<p>The format.</p>"""
    repository_name: NotRequired[
        "capo_continuum.types.build_repository_name.BuildRepositoryName"
    ]
    """<p>The repository Name.</p>"""
    patch_sha256: "capo_continuum.types.artifact_sha256.ArtifactSha256"
    """<p>The patch Sha256.</p>"""
    size_bytes: "int"
    """<p>The size Bytes.</p>"""
    delivery: NotRequired["capo_continuum.types.patch_delivery.PatchDelivery"]
    """<p>Delivery of a patch to a destination the customer owns: an object in the environment's source bucket or a pull request in the source repository.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PatchBody:
    out: PatchBody = {}  # type: ignore[typeddict-item]
    if data.get("patch") is not None:
        out["patch"] = data["patch"]
    else:
        out["patch"] = ""
    if data.get("format") is not None:
        import capo_continuum.types.patch_format

        out["format"] = capo_continuum.types.patch_format._deserialize_json(
            data["format"]
        )
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("patchSha256") is not None:
        out["patch_sha256"] = data["patchSha256"]
    else:
        out["patch_sha256"] = ""
    if data.get("sizeBytes") is not None:
        out["size_bytes"] = data["sizeBytes"]
    else:
        out["size_bytes"] = 0
    if data.get("delivery") is not None:
        import capo_continuum.types.patch_delivery

        out["delivery"] = capo_continuum.types.patch_delivery._deserialize_json(
            data["delivery"]
        )
    return out
