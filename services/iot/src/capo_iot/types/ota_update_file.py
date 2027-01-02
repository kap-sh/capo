"""Generated from Smithy shape ``com.amazonaws.iot#OTAUpdateFile``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.attributes_map
    import capo_iot.types.code_signing
    import capo_iot.types.file_location
    import capo_iot.types.file_name
    import capo_iot.types.file_type
    import capo_iot.types.ota_update_file_version


class OTAUpdateFile(TypedDict, closed=True):
    file_name: NotRequired["capo_iot.types.file_name.FileName"]
    """<p>The name of the file.</p>"""
    file_type: NotRequired["capo_iot.types.file_type.FileType"]
    """<p>An integer value you can include in the job document to allow your devices to identify the type of file received from the cloud.</p>"""
    file_version: NotRequired[
        "capo_iot.types.ota_update_file_version.OTAUpdateFileVersion"
    ]
    """<p>The file version.</p>"""
    file_location: NotRequired["capo_iot.types.file_location.FileLocation"]
    """<p>The location of the updated firmware.</p>"""
    code_signing: NotRequired["capo_iot.types.code_signing.CodeSigning"]
    """<p>The code signing method of the file.</p>"""
    attributes: NotRequired["capo_iot.types.attributes_map.AttributesMap"]
    """<p>A list of name-attribute pairs. They won't be sent to devices as a part of the Job document.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OTAUpdateFile) -> dict:
    out: dict = {}
    if "file_name" in value:
        out["fileName"] = value["file_name"]
    if "file_type" in value:
        out["fileType"] = value["file_type"]
    if "file_version" in value:
        out["fileVersion"] = value["file_version"]
    if "file_location" in value:
        import capo_iot.types.file_location

        out["fileLocation"] = capo_iot.types.file_location._serialize_json(
            value["file_location"]
        )
    if "code_signing" in value:
        import capo_iot.types.code_signing

        out["codeSigning"] = capo_iot.types.code_signing._serialize_json(
            value["code_signing"]
        )
    if "attributes" in value:
        import capo_iot.types.attributes_map

        out["attributes"] = capo_iot.types.attributes_map._serialize_json(
            value["attributes"]
        )
    return out


def _deserialize_json(data: dict) -> OTAUpdateFile:
    out: OTAUpdateFile = {}  # type: ignore[typeddict-item]
    if data.get("fileName") is not None:
        out["file_name"] = data["fileName"]
    if data.get("fileType") is not None:
        out["file_type"] = data["fileType"]
    if data.get("fileVersion") is not None:
        out["file_version"] = data["fileVersion"]
    if data.get("fileLocation") is not None:
        import capo_iot.types.file_location

        out["file_location"] = capo_iot.types.file_location._deserialize_json(
            data["fileLocation"]
        )
    if data.get("codeSigning") is not None:
        import capo_iot.types.code_signing

        out["code_signing"] = capo_iot.types.code_signing._deserialize_json(
            data["codeSigning"]
        )
    if data.get("attributes") is not None:
        import capo_iot.types.attributes_map

        out["attributes"] = capo_iot.types.attributes_map._deserialize_json(
            data["attributes"]
        )
    return out
