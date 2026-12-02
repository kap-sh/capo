"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.connection_filter_name
    import capo_assurance.types.filter_value_list


class ConnectionFilter(TypedDict, closed=True):
    name: "capo_assurance.types.connection_filter_name.ConnectionFilterName"
    """<p>The connection attribute to match. The only valid value is <code>connection-type</code>, which matches the provider type of the connection, such as <code>s3</code>.</p>"""
    values: "capo_assurance.types.filter_value_list.FilterValueList"
    """<p>The values to match the attribute against. A connection matches if its attribute equals any of the values.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectionFilter) -> dict:
    out: dict = {}
    import capo_assurance.types.connection_filter_name

    out["name"] = capo_assurance.types.connection_filter_name.serialize_cbor(
        value["name"]
    )
    import capo_assurance.types.filter_value_list

    out["values"] = capo_assurance.types.filter_value_list.serialize_cbor(
        value["values"]
    )
    return out


def deserialize_cbor(data: dict) -> ConnectionFilter:
    out: ConnectionFilter = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_assurance.types.connection_filter_name

        out["name"] = capo_assurance.types.connection_filter_name.deserialize_cbor(
            data["name"]
        )
    else:
        import typing

        out["name"] = typing.cast(
            "capo_assurance.types.connection_filter_name.ConnectionFilterName", ""
        )
    if data.get("values") is not None:
        import capo_assurance.types.filter_value_list

        out["values"] = capo_assurance.types.filter_value_list.deserialize_cbor(
            data["values"]
        )
    else:
        out["values"] = []
    return out
