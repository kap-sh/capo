"""Generated from Smithy shape ``com.amazonaws.cloudtrail#RequestWidgetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.request_widget

RequestWidgetList: TypeAlias = list[
    "capo_cloudtrail.types.request_widget.RequestWidget"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RequestWidgetList) -> list:
    import capo_cloudtrail.types.request_widget

    out: list = []
    for item in value:
        out.append(capo_cloudtrail.types.request_widget._serialize_aws_json_1_1(item))
    return out
