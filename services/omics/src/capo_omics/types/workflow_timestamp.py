"""Generated from Smithy shape ``com.amazonaws.omics#WorkflowTimestamp``."""

import datetime
from typing import TypeAlias

WorkflowTimestamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> WorkflowTimestamp:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
