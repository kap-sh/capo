"""Generated from Smithy shape ``com.amazonaws.pinpointemail#CloudWatchDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.cloud_watch_dimension_configurations


class CloudWatchDestination(TypedDict, closed=True):
    dimension_configurations: "capo_pinpoint_email.types.cloud_watch_dimension_configurations.CloudWatchDimensionConfigurations"
    """<p>An array of objects that define the dimensions to use when you send email events to Amazon CloudWatch.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CloudWatchDestination) -> dict:
    out: dict = {}
    import capo_pinpoint_email.types.cloud_watch_dimension_configurations

    out["DimensionConfigurations"] = (
        capo_pinpoint_email.types.cloud_watch_dimension_configurations._serialize_json(
            value["dimension_configurations"]
        )
    )
    return out


def _deserialize_json(data: dict) -> CloudWatchDestination:
    out: CloudWatchDestination = {}  # type: ignore[typeddict-item]
    if data.get("DimensionConfigurations") is not None:
        import capo_pinpoint_email.types.cloud_watch_dimension_configurations

        out["dimension_configurations"] = (
            capo_pinpoint_email.types.cloud_watch_dimension_configurations._deserialize_json(
                data["DimensionConfigurations"]
            )
        )
    else:
        out["dimension_configurations"] = []
    return out
