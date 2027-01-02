"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Source``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.location
    import capo_iotsitewise.types.string


class Source(TypedDict, closed=True):
    arn: NotRequired["capo_iotsitewise.types.string.String"]
    """<p>Contains the ARN of the dataset. If the source is Kendra, it's the ARN of the Kendra index.</p>"""
    location: NotRequired["capo_iotsitewise.types.location.Location"]
    """<p>Contains the location information where the cited text is originally stored. For example, if the data source is Kendra, and the text synchronized is from an S3 bucket, then the location refers to an S3 object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Source:
    out: Source = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("location") is not None:
        import capo_iotsitewise.types.location

        out["location"] = capo_iotsitewise.types.location._deserialize_json(
            data["location"]
        )
    return out
