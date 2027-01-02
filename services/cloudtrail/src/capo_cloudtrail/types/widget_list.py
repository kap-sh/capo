"""Generated from Smithy shape ``com.amazonaws.cloudtrail#WidgetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.widget

WidgetList: TypeAlias = list["capo_cloudtrail.types.widget.Widget"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WidgetList:
    import capo_cloudtrail.types.widget

    out: WidgetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.widget._deserialize_aws_json_1_1(item))
    return out
