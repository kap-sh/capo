"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#DataAutomationLibraryStatus``."""

from typing import Literal, TypeAlias, cast

"""Status of DataAutomationLibrary"""
DataAutomationLibraryStatus: TypeAlias = Literal[
    "ACTIVE",
    "DELETING",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DataAutomationLibraryStatus:
    return cast(DataAutomationLibraryStatus, data)
