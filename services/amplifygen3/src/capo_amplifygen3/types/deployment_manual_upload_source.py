"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentManualUploadSource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.source_type
    import capo_amplifygen3.types.source_upload_id


class DeploymentManualUploadSource(TypedDict, closed=True):
    source_upload_id: "capo_amplifygen3.types.source_upload_id.SourceUploadId"
    """<p>The ID of the source upload.</p>"""
    source_type: "capo_amplifygen3.types.source_type.SourceType"
    """<p>The type of source, such as source code or a prebuilt artifact. If you use PREBUILT_ARTIFACT, Amplify Gen 3 uploads your source as-is; however, when you deploy your app, Amplify Gen 3 still optimizes artifacts for performance.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentManualUploadSource) -> dict:
    out: dict = {}
    out["SourceUploadId"] = value["source_upload_id"]
    import capo_amplifygen3.types.source_type

    out["SourceType"] = capo_amplifygen3.types.source_type.serialize_json(
        value["source_type"]
    )
    return out


def deserialize_json(data: dict) -> DeploymentManualUploadSource:
    out: DeploymentManualUploadSource = {}  # type: ignore[typeddict-item]
    if data.get("SourceUploadId") is not None:
        out["source_upload_id"] = data["SourceUploadId"]
    else:
        out["source_upload_id"] = ""
    if data.get("SourceType") is not None:
        import capo_amplifygen3.types.source_type

        out["source_type"] = capo_amplifygen3.types.source_type.deserialize_json(
            data["SourceType"]
        )
    else:
        import typing

        out["source_type"] = typing.cast(
            "capo_amplifygen3.types.source_type.SourceType", ""
        )
    return out
