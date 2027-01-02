"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DeploymentCloseDateTimeStamp``."""

import datetime
from typing import TypeAlias

DeploymentCloseDateTimeStamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> DeploymentCloseDateTimeStamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
