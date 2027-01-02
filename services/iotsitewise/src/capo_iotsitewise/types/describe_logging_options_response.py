"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DescribeLoggingOptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iotsitewise.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iotsitewise.types.logging_options


class DescribeLoggingOptionsResponse(TypedDict, closed=True):
    logging_options: "capo_iotsitewise.types.logging_options.LoggingOptions"
    """<p>The current logging options.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeLoggingOptionsResponse:
    out: DescribeLoggingOptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("loggingOptions") is not None:
        import capo_iotsitewise.types.logging_options

        out["logging_options"] = (
            capo_iotsitewise.types.logging_options._deserialize_json(
                data["loggingOptions"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeLoggingOptionsResponse.logging_options required"
        )
    return out
