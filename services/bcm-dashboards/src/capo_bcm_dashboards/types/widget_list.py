"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#WidgetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.widget

WidgetList: TypeAlias = list["capo_bcm_dashboards.types.widget.Widget"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: WidgetList) -> list:
    import capo_bcm_dashboards.types.widget

    out: list = []
    for item in value:
        out.append(capo_bcm_dashboards.types.widget._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> WidgetList:
    import capo_bcm_dashboards.types.widget

    out: WidgetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bcm_dashboards.types.widget._deserialize_aws_json_1_0(item))
    return out
