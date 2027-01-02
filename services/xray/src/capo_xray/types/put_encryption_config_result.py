"""Generated from Smithy shape ``com.amazonaws.xray#PutEncryptionConfigResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.encryption_config


class PutEncryptionConfigResult(TypedDict, closed=True):
    encryption_config: NotRequired["capo_xray.types.encryption_config.EncryptionConfig"]
    """<p>The new encryption configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutEncryptionConfigResult:
    out: PutEncryptionConfigResult = {}  # type: ignore[typeddict-item]
    if data.get("EncryptionConfig") is not None:
        import capo_xray.types.encryption_config

        out["encryption_config"] = capo_xray.types.encryption_config._deserialize_json(
            data["EncryptionConfig"]
        )
    return out
