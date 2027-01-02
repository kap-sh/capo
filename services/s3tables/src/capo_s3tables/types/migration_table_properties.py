"""Generated from Smithy shape ``com.amazonaws.s3tables#MigrationTableProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.compression_codec
    import capo_s3tables.types.data_file_format


class MigrationTableProperties(TypedDict, closed=True):
    write_format: "capo_s3tables.types.data_file_format.DataFileFormat"
    """<p>The file format of the data files. The only supported format is <code>parquet</code>, the default.</p>"""
    iceberg_format_version: "int"
    """<p>The Iceberg format version of the destination table. Valid values are <code>2</code> and <code>3</code>. The default is <code>2</code>.</p>"""
    compression_codec: "capo_s3tables.types.compression_codec.CompressionCodec"
    """<p>The compression codec of the data files. The default is <code>zstd</code>.</p>"""
    dictionary_encoding: "bool"
    """<p>Specifies whether the data files use dictionary encoding. The default is <code>true</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MigrationTableProperties) -> dict:
    out: dict = {}
    import capo_s3tables.types.data_file_format

    out["writeFormat"] = capo_s3tables.types.data_file_format._serialize_json(
        value.get("write_format", "parquet")
    )
    out["icebergFormatVersion"] = value.get("iceberg_format_version", 2)
    import capo_s3tables.types.compression_codec

    out["compressionCodec"] = capo_s3tables.types.compression_codec._serialize_json(
        value.get("compression_codec", "zstd")
    )
    out["dictionaryEncoding"] = value.get("dictionary_encoding", True)
    return out
