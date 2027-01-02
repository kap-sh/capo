"""Generated from Smithy shape ``com.amazonaws.databrew#ColumnStatisticsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_databrew.errors import DeserializationError

if TYPE_CHECKING:
    import capo_databrew.types.column_selector_list
    import capo_databrew.types.statistics_configuration


class ColumnStatisticsConfiguration(TypedDict, closed=True):
    selectors: NotRequired[
        "capo_databrew.types.column_selector_list.ColumnSelectorList"
    ]
    """<p>List of column selectors. Selectors can be used to select columns from the dataset. When selectors are undefined, configuration will be applied to all supported columns. </p>"""
    statistics: "capo_databrew.types.statistics_configuration.StatisticsConfiguration"
    """<p>Configuration for evaluations. Statistics can be used to select evaluations and override parameters of evaluations. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnStatisticsConfiguration) -> dict:
    out: dict = {}
    if "selectors" in value:
        import capo_databrew.types.column_selector_list

        out["Selectors"] = capo_databrew.types.column_selector_list._serialize_json(
            value["selectors"]
        )
    import capo_databrew.types.statistics_configuration

    out["Statistics"] = capo_databrew.types.statistics_configuration._serialize_json(
        value["statistics"]
    )
    return out


def _deserialize_json(data: dict) -> ColumnStatisticsConfiguration:
    out: ColumnStatisticsConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Selectors") is not None:
        import capo_databrew.types.column_selector_list

        out["selectors"] = capo_databrew.types.column_selector_list._deserialize_json(
            data["Selectors"]
        )
    if data.get("Statistics") is not None:
        import capo_databrew.types.statistics_configuration

        out["statistics"] = (
            capo_databrew.types.statistics_configuration._deserialize_json(
                data["Statistics"]
            )
        )
    else:
        raise DeserializationError("ColumnStatisticsConfiguration.statistics required")
    return out
