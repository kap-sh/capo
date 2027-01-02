"""Generated from Smithy shape ``com.amazonaws.autoscaling#LoadForecasts``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.load_forecast

LoadForecasts: TypeAlias = list["capo_auto_scaling.types.load_forecast.LoadForecast"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LoadForecasts:
    import capo_auto_scaling.types.load_forecast

    out: LoadForecasts = []
    for child in el.findall("member"):
        out.append(capo_auto_scaling.types.load_forecast._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> LoadForecasts:
    import capo_auto_scaling.types.load_forecast

    out: LoadForecasts = []
    for child in parent.findall(tag):
        out.append(capo_auto_scaling.types.load_forecast._deserialize_query(child))
    return out
