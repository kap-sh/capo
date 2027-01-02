"""Generated from Smithy shape ``com.amazonaws.databrew#OutputFormatOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.csv_output_options


class OutputFormatOptions(TypedDict, closed=True):
    csv: NotRequired["capo_databrew.types.csv_output_options.CsvOutputOptions"]
    """<p>Represents a set of options that define the structure of comma-separated value (CSV) job output.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OutputFormatOptions) -> dict:
    out: dict = {}
    if "csv" in value:
        import capo_databrew.types.csv_output_options

        out["Csv"] = capo_databrew.types.csv_output_options._serialize_json(
            value["csv"]
        )
    return out


def _deserialize_json(data: dict) -> OutputFormatOptions:
    out: OutputFormatOptions = {}  # type: ignore[typeddict-item]
    if data.get("Csv") is not None:
        import capo_databrew.types.csv_output_options

        out["csv"] = capo_databrew.types.csv_output_options._deserialize_json(
            data["Csv"]
        )
    return out
