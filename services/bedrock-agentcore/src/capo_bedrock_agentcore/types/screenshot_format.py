"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ScreenshotFormat``."""

from typing import Literal, TypeAlias

"""<p>The image format for a browser screenshot.</p>"""
ScreenshotFormat: TypeAlias = Literal["PNG",]


# --- restJson1 ser/de ---
def _serialize_json(value: ScreenshotFormat) -> str:
    return value
