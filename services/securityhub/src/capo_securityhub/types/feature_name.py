"""Generated from Smithy shape ``com.amazonaws.securityhub#FeatureName``."""

from typing import Literal, TypeAlias

"""<p>The name of an opt-in feature. Valid values: <code>NETWORK_SCANNING</code>.</p>"""
FeatureName: TypeAlias = Literal["NETWORK_SCANNING",]


# --- restJson1 ser/de ---
def _serialize_json(value: FeatureName) -> str:
    return value
