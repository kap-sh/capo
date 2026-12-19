"""Generated from Smithy shape ``com.amazonaws.dsql#ClusterDeletionTime``."""

import datetime
from typing import TypeAlias

"""<p>The last point in time that Aurora DSQL keeps data for a deleted cluster. It's close to the time when you deleted the cluster.</p>"""
ClusterDeletionTime: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def serialize_json(value: ClusterDeletionTime) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()


def deserialize_json(data: float) -> ClusterDeletionTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
