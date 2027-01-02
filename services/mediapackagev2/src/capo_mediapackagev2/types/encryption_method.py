"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#EncryptionMethod``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackagev2.types.cmaf_encryption_method
    import capo_mediapackagev2.types.ism_encryption_method
    import capo_mediapackagev2.types.ts_encryption_method


class EncryptionMethod(TypedDict, closed=True):
    ts_encryption_method: NotRequired[
        "capo_mediapackagev2.types.ts_encryption_method.TsEncryptionMethod"
    ]
    """<p>The encryption method to use.</p>"""
    cmaf_encryption_method: NotRequired[
        "capo_mediapackagev2.types.cmaf_encryption_method.CmafEncryptionMethod"
    ]
    """<p>The encryption method to use.</p>"""
    ism_encryption_method: NotRequired[
        "capo_mediapackagev2.types.ism_encryption_method.IsmEncryptionMethod"
    ]
    """<p>The encryption method used for Microsoft Smooth Streaming (MSS) content. This specifies how the MSS segments are encrypted to protect the content during delivery to client players.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EncryptionMethod) -> dict:
    out: dict = {}
    if "ts_encryption_method" in value:
        import capo_mediapackagev2.types.ts_encryption_method

        out["TsEncryptionMethod"] = (
            capo_mediapackagev2.types.ts_encryption_method._serialize_json(
                value["ts_encryption_method"]
            )
        )
    if "cmaf_encryption_method" in value:
        import capo_mediapackagev2.types.cmaf_encryption_method

        out["CmafEncryptionMethod"] = (
            capo_mediapackagev2.types.cmaf_encryption_method._serialize_json(
                value["cmaf_encryption_method"]
            )
        )
    if "ism_encryption_method" in value:
        import capo_mediapackagev2.types.ism_encryption_method

        out["IsmEncryptionMethod"] = (
            capo_mediapackagev2.types.ism_encryption_method._serialize_json(
                value["ism_encryption_method"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EncryptionMethod:
    out: EncryptionMethod = {}  # type: ignore[typeddict-item]
    if data.get("TsEncryptionMethod") is not None:
        import capo_mediapackagev2.types.ts_encryption_method

        out["ts_encryption_method"] = (
            capo_mediapackagev2.types.ts_encryption_method._deserialize_json(
                data["TsEncryptionMethod"]
            )
        )
    if data.get("CmafEncryptionMethod") is not None:
        import capo_mediapackagev2.types.cmaf_encryption_method

        out["cmaf_encryption_method"] = (
            capo_mediapackagev2.types.cmaf_encryption_method._deserialize_json(
                data["CmafEncryptionMethod"]
            )
        )
    if data.get("IsmEncryptionMethod") is not None:
        import capo_mediapackagev2.types.ism_encryption_method

        out["ism_encryption_method"] = (
            capo_mediapackagev2.types.ism_encryption_method._deserialize_json(
                data["IsmEncryptionMethod"]
            )
        )
    return out
