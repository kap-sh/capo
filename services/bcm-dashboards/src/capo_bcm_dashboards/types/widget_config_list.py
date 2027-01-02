"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#WidgetConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.widget_config

WidgetConfigList: TypeAlias = list[
    "capo_bcm_dashboards.types.widget_config.WidgetConfig"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: WidgetConfigList) -> list:
    import capo_bcm_dashboards.types.widget_config

    out: list = []
    for item in value:
        out.append(
            capo_bcm_dashboards.types.widget_config._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> WidgetConfigList:
    import capo_bcm_dashboards.types.widget_config

    out: WidgetConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_dashboards.types.widget_config._deserialize_aws_json_1_0(item)
        )
    return out
